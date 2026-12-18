"""Tooling to manage the reverse proxying of requests to an upstream STAC API."""

import logging
import re
import time
import unicodedata
from dataclasses import dataclass, field
from typing import Optional
from urllib.parse import quote_from_bytes

import httpx
from fastapi import Request
from starlette.datastructures import MutableHeaders
from starlette.responses import Response

from stac_auth_proxy.utils.middleware import bad_request
from stac_auth_proxy.utils.requests import build_server_timing_header, checked_path

logger = logging.getLogger(__name__)

# Non-empty segments of characters that httpx re-encodes and the upstream decodes
# back to the same value, plus an optional trailing slash (path rules match "/x/" as
# "/x"): printable ASCII, space and non-ASCII. Excludes "%" (decoded again
# upstream), "?" and "#" (truncate the path), ";" (path parameter delimiter for some
# servers), "\" (treated as "/" by some servers) and control characters.
_FORWARDABLE_PATH = re.compile(
    r"(?:/[A-Za-z0-9\-._~!$&'()*+,=:@\"<>\[\]^`{|} \u00a0-\U0010ffff]+)*/?"
)


def is_forwardable(path: str) -> bool:
    """
    Whether the upstream will act on the same decoded path the checks matched on.

    The upstream sees a re-encoded and possibly normalized path, so e.g. "%252F"
    decoded a second time upstream or "..%2F" dot segments collapsed by httpx would
    let a request skip checks meant for the path it actually reaches. Only an
    allowlisted, already-normalized form is forwarded.
    """
    return (
        bool(_FORWARDABLE_PATH.fullmatch(path))
        and not any(segment in (".", "..") for segment in path.split("/"))
        # An NFKC-normalizing gateway or upstream would act on another path (e.g.
        # fullwidth "\uff0e\uff0e\uff0f" is "../") than the checks and policies saw
        and unicodedata.normalize("NFKC", path) == path
    )


@dataclass
class ReverseProxyHandler:
    """Reverse proxy functionality."""

    upstream: str
    client: httpx.AsyncClient = None
    timeout: httpx.Timeout = field(default_factory=lambda: httpx.Timeout(timeout=15.0))

    proxy_name: str = "stac-auth-proxy"
    override_host: bool = True
    legacy_forwarded_headers: bool = False
    max_response_bytes: Optional[int] = None

    def __post_init__(self):
        """Initialize the HTTP client."""
        self.client = self.client or httpx.AsyncClient(
            base_url=self.upstream,
            timeout=self.timeout,
            http2=True,
        )

    def _prepare_headers(self, request: Request) -> MutableHeaders:
        """
        Prepare headers for the proxied request. Construct a Forwarded header to inform
        the upstream API about the original request context, which will allow it to
        properly construct URLs in responses (namely, in the Links). If there are
        existing X-Forwarded-*/Forwarded headers (typically, in situations where the
        STAC Auth Proxy is behind a proxy like Traefik or NGINX), we use those values.
        """
        headers = MutableHeaders(request.headers)
        headers.setdefault("Via", f"1.1 {self.proxy_name}")

        proxy_client = headers.get(
            "X-Forwarded-For", request.client.host if request.client else "unknown"
        )
        proxy_proto = headers.get("X-Forwarded-Proto", request.url.scheme)
        proxy_host = headers.get("X-Forwarded-Host", request.url.netloc)
        proxy_port = str(headers.get("X-Forwarded-Port", request.url.port))
        proxy_path = headers.get("X-Forwarded-Path", request.base_url.path)

        # NOTE: If we don't include a port, it's possible that the upstream server may
        # mistakenly use the port from the Host header (which may be the internal port
        # of the upstream server) when constructing URLs.
        forwarded_host = proxy_host
        if proxy_port:
            forwarded_host = f"{forwarded_host}:{proxy_port}"

        headers.setdefault(
            "Forwarded",
            f"for={proxy_client};host={forwarded_host};proto={proxy_proto};path={proxy_path}",
        )

        # NOTE: This is useful if the upstream API does not support the Forwarded header
        # and there were no existing X-Forwarded-* headers on the incoming request.
        if self.legacy_forwarded_headers:
            headers.setdefault("X-Forwarded-For", proxy_client)
            headers.setdefault("X-Forwarded-Host", proxy_host)
            headers.setdefault("X-Forwarded-Path", proxy_path)
            headers.setdefault("X-Forwarded-Proto", proxy_proto)
            headers.setdefault("X-Forwarded-Port", proxy_port)

        # Set host to the upstream host
        if self.override_host:
            headers["Host"] = self.client.base_url.netloc.decode("utf-8")

        return headers

    async def proxy_request(self, request: Request) -> Response:
        """Proxy a request to the upstream STAC API."""
        path = checked_path(request.scope)
        if not is_forwardable(path):
            return bad_request("Invalid request path.")
        headers = self._prepare_headers(request)

        # https://github.com/fastapi/fastapi/discussions/7382#discussioncomment-5136466
        rp_req = self.client.build_request(
            request.method,
            url=httpx.URL(
                path=path,
                # The raw query string, as filter factories saw it: request.url.query
                # is truncated at a raw "#". Escape only what httpx rejects ("#",
                # space, non-ASCII), leaving existing escapes and delimiters as-is.
                query=quote_from_bytes(
                    request.scope.get("query_string", b""),
                    safe="!$&'()*+,;=:@/?%[]",
                ).encode("ascii"),
            ),
            headers=headers,
            content=request.stream(),
        )

        # NOTE: HTTPX adds headers, so we need to trim them before sending request
        for h in rp_req.headers:
            if h not in headers:
                del rp_req.headers[h]

        logger.debug(f"Proxying request to {rp_req.url}")

        start_time = time.perf_counter()
        try:
            rp_resp = await self.client.send(rp_req, stream=True)
        except httpx.TimeoutException:
            return Response(status_code=504, content=b"Upstream timed out")
        except httpx.ConnectError:
            return Response(status_code=502, content=b"Upstream unreachable")
        proxy_time = time.perf_counter() - start_time
        rp_resp.headers["Server-Timing"] = build_server_timing_header(
            rp_resp.headers.get("Server-Timing"),
            name="upstream",
            dur=proxy_time,
            desc="Upstream processing time",
        )
        logger.debug(
            f"Received response status {rp_resp.status_code!r} from {rp_req.url} in {proxy_time:.3f}s"
        )

        # We read the content here to make use of HTTPX's decompression, ensuring we have
        # non-compressed content for the middleware to work with.
        if self.max_response_bytes is None:
            content = await rp_resp.aread()
        else:
            buffer = bytearray()
            async for chunk in rp_resp.aiter_bytes():
                buffer += chunk
                if len(buffer) > self.max_response_bytes:
                    await rp_resp.aclose()
                    logger.warning(
                        f"Upstream response from {rp_req.url} exceeds {self.max_response_bytes} bytes"
                    )
                    return Response(
                        status_code=500,
                        content=b"Upstream response too large; request fewer items or fields",
                    )
            content = bytes(buffer)
        if rp_resp.headers.get("Content-Encoding"):
            del rp_resp.headers["Content-Encoding"]
            # The upstream length is the compressed one; Response sets the real one
            rp_resp.headers.pop("Content-Length", None)

        return Response(
            content=content,
            status_code=rp_resp.status_code,
            headers=dict(rp_resp.headers),
        )
