# Configuration

The application is configurable via environment variables.

## Core

### `UPSTREAM_URL`

: STAC API URL

    - **Type:** HTTP(S) URL
    - **Required:** Yes
    - **Example:** `https://your-stac-api.com/stac`

### `UPSTREAM_TIMEOUT`

: Timeout (in seconds) for requests forwarded to the upstream STAC API

    - **Type:** float
    - **Required:** No, defaults to `15.0`
    - **Example:** `60.0`, `120`

    > [!TIP]
    > Increase this if your upstream API is slow to respond to expensive queries (e.g. large search results or heavy CQL2 filters) and you are seeing `500` errors caused by upstream timeouts.

### `UPSTREAM_MAX_RESPONSE_BYTES`

: Largest upstream response body (in bytes, after decompression) the proxy will hold. A larger response is dropped and the client gets a `500`.

    - **Type:** integer
    - **Required:** No, defaults to no limit
    - **Example:** `104857600` (100 MiB)

    > [!TIP]
    > The proxy holds each response in memory, and parses JSON responses to process their links and filters, which takes several times the body's size. Set this below what fits in the proxy's memory, so one large search (e.g. a big `limit` of items with detailed geometries) fails on its own instead of exhausting the proxy's memory for every client.

### `WAIT_FOR_UPSTREAM`

: Wait for upstream API to become available before starting proxy

    - **Type:** boolean
    - **Required:** No, defaults to `true`
    - **Example:** `false`, `1`, `True`

### `CHECK_CONFORMANCE`

: Ensure upstream API conforms to required conformance classes before starting proxy

    - **Type:** boolean
    - **Required:** No, defaults to `true`
    - **Example:** `false`, `1`, `True`

### `ENABLE_COMPRESSION`

: Enable response compression

    - **Type:** boolean
    - **Required:** No, defaults to `true`
    - **Example:** `false`, `1`, `True`

### `PROXY_OPTIONS`

: Proxy OPTIONS requests to the upstream API instead of handling CORS locally

    - **Type:** boolean
    - **Required:** No, defaults to `false`
    - **Example:** `false`, `1`, `True`

    > [!TIP]
    > **Default (`false`):** The proxy handles CORS preflight requests locally using Starlette's `CORSMiddleware`. OPTIONS requests are answered directly by the proxy with appropriate CORS headers, and CORS headers are included on all responses (including `401`/`403` errors) so that browser clients can read error details. Configure the CORS behavior with the `CORS_*` settings below.
    >
    > **Enable (`true`):** OPTIONS requests are forwarded to the upstream API, which is then responsible for CORS handling.

### `HEALTHZ_PREFIX`

: Path prefix for health check endpoints

    - **Type:** string
    - **Required:** No, defaults to `/healthz`
    - **Example:** `''` (disabled)

### `OVERRIDE_HOST`

: Override the host header before forwarding requests to the upstream API.

    - **Type:** boolean
    - **Required:** No, defaults to `true`
    - **Example:** `false`, `1`, `True`

    > [!TIP]
    > **Default (`true`):** Overrides the [`Host` header](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Host) in requests sent to the upstream API to match the upstream API origin, enabling proper `link` element construction via the [`Forwarded` header](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Forwarded).
    >
    > **Disable (`false`):** Preserves the original `Host` header in requests sent to the upstream API so that the upstream API can use it when generating `link` elements instead of relying on proxy headers.

### `ROOT_PATH`

: Path prefix for the proxy API

    - **Type:** string
    - **Required:** No, defaults to `''` (root path)
    - **Example:** `/api/v1`
    - Trailing slashes are dropped (`/api/v1/` is treated as `/api/v1`)

    > [!NOTE]
    > This is independent of the upstream API's path. The proxy will handle removing this prefix from incoming requests and adding it to outgoing links.
    >
    > Requests whose path still starts with the app's root path after this prefix is removed (e.g. `/stac/stac/...`) are rejected with a 404. So do not choose a `ROOT_PATH` that matches the first segment of an upstream path; for example, `ROOT_PATH=/api` blocks the upstream's `/api` OpenAPI endpoint.

    > [!WARNING]
    > Give the upstream API its own prefix with `uvicorn --root-path` or in `UPSTREAM_URL`, not with an app-level root path such as stac-fastapi's `ROOT_PATH`. See [Upstream APIs served from a non-root path](tips.md#upstream-apis-served-from-a-non-root-path).

### `ROOT_PATH_SKIP_PREFIXES`

: Path prefixes that should **not** get `ROOT_PATH` added

    - **Type:** comma-separated list of path prefixes
    - **Required:** No, defaults to `''` (add `ROOT_PATH` to all same-host links)
    - **Example:** `/raster,/vector,/browser`

    > [!NOTE]
    > The proxy usually **adds** `ROOT_PATH` to same-host links that do not have it yet (e.g. `/collections` → `/stac/collections`). That is intentional: upstream often returns links without `ROOT_PATH`.
    >
    > The problem is when other apps live on the same host (e.g. a tiler at `/raster`). Their links look like same-host links too, so the proxy would turn `/raster/...` into `/stac/raster/...` and break them. List those other apps' path prefixes here so they are left alone. (If a link still uses the upstream hostname, the proxy can still rewrite the host to the public one; only the `ROOT_PATH` add is skipped.)
    >
    > Matching is by path segment: `/raster` matches `/raster` and `/raster/...`, but not `/rasterfoo`.

## Authentication

### `OIDC_DISCOVERY_URL`

: OpenID Connect discovery document URL

    - **Type:** HTTP(S) URL
    - **Required:** Yes
    - **Example:** `https://auth.example.com/.well-known/openid-configuration`

    > [!NOTE]
    > The `iss` (issuer) claim of every JWT must match the `issuer` named in this document, unless [`OIDC_ISSUER`](#oidc_issuer) is set.

### `OIDC_DISCOVERY_INTERNAL_URL`

: Internal network OpenID Connect discovery document URL

    - **Type:** HTTP(S) URL
    - **Required:** No, defaults to the value of `OIDC_DISCOVERY_URL`
    - **Example:** `http://auth/.well-known/openid-configuration`

### `OIDC_ISSUER`

: Expected issuer of incoming JWTs

    - **Type:** string
    - **Required:** No, defaults to the `issuer` of the OIDC discovery document
    - **Example:** `https://auth.example.com/realms/example`

    > [!NOTE]
    > The `iss` (issuer) claim of every JWT must match this value. Set this when the discovery document fetched via [`OIDC_DISCOVERY_INTERNAL_URL`](#oidc_discovery_internal_url) reports a different issuer than the one in issued tokens (e.g. Keycloak deriving the issuer from the request's hostname).

### `ALLOWED_JWT_AUDIENCES`

: Unique identifier(s) of API resource server(s)

    - **Type:** string
    - **Required:** No
    - **Example:** `https://auth.example.audience.1.net,https://auth.example.audience.2.net`

    > [!NOTE]
    > A comma-separated list of the intended recipient(s) of the JWT. At least one audience value must match the `aud` (audience) claim present in the incoming JWT. If unset, the API will not impose a check on the `aud` claim

### `DEFAULT_PUBLIC`

: Default access policy for endpoints

    - **Type:** boolean
    - **Required:** No, defaults to `false`
    - **Example:** `false`, `1`, `True`

### `PRIVATE_ENDPOINTS`

: Endpoints explicitly marked as requiring authentication and possibly scopes

    - **Type:** JSON object mapping regex patterns to HTTP methods OR tuples of an HTTP method and string representing required scopes
    - **Note:** Patterns are matched case-insensitively, since some upstream APIs (e.g. stac-server) route paths case-insensitively
    - **Required:** No, defaults to the following:
    ```json
    {
      "^/collections$": ["POST"],
      "^/collections/([^/]+)$": ["PUT", "PATCH", "DELETE"],
      "^/collections/([^/]+)/items$": ["POST"],
      "^/collections/([^/]+)/items/([^/]+)$": ["PUT", "PATCH", "DELETE"],
      "^/collections/([^/]+)/bulk_items$": ["POST"]
    }
    ```

### `PUBLIC_ENDPOINTS`

: Endpoints explicitly marked as not requiring authentication, used when `DEFAULT_PUBLIC == False`

    - **Type:** JSON object mapping regex patterns to HTTP methods
    - **Note:** Patterns are matched exactly as written (case-sensitively, trailing slash included), so a differently-cased path falls back to requiring authentication. Write public rules as what to allow, not what to exclude: an exclusion such as `^/(?!admin)` doesn't exclude `/ADMIN`, which a case-insensitive upstream (Express) routes to `/admin`
    - **Required:** No, defaults to the following:
    ```json
    {
      "^/$": ["GET"],
      "^/api.html$": ["GET"],
      "^/api$": ["GET"],
      "^/conformance$": ["GET"],
      "^/docs/oauth2-redirect": ["GET"],
      "^/healthz": ["GET"],
      "^/_mgmt/ping": ["GET"],
      "^/_mgmt/health": ["GET"],
      "^/_mgmt/metrics": ["GET"]
    }
    ```
    > [!NOTE]
    > `/_mgmt/metrics` is only served when the `metrics` extra is installed (`pip install stac-auth-proxy[metrics]`); otherwise it's automatically dropped from `PUBLIC_ENDPOINTS` at startup.

### `ENABLE_AUTHENTICATION_EXTENSION`

: Enable authentication extension in STAC API responses

    - **Type:** boolean
    - **Required:** No, defaults to `true`
    - **Example:** `false`, `1`, `True`

## OpenAPI / Swagger UI

### `OPENAPI_SPEC_ENDPOINT`

: Path of OpenAPI specification, used for augmenting spec response with auth configuration

    - **Type:** string or null
    - **Required:** No, defaults to `/api`
    - **Example:** `''` (disabled)

### `OPENAPI_AUTH_SCHEME_NAME`

: Name of the auth scheme to use in the OpenAPI spec

    - **Type:** string
    - **Required:** No, defaults to `oidcAuth`
    - **Example:** `jwtAuth`

### `OPENAPI_AUTH_SCHEME_OVERRIDE`

: Override for the auth scheme in the OpenAPI spec

    - **Type:** JSON object
    - **Required:** No, defaults to `null` (disabled)
    - **Example:**
    ```json
    {
      "type": "http",
      "scheme": "bearer",
      "bearerFormat": "JWT",
      "description": "Paste your raw JWT here. This API uses Bearer token authorization.\n"
    }
    ```

### `SWAGGER_UI_ENDPOINT`

: Path of Swagger UI, used to indicate that a custom Swagger UI should be hosted, typically useful when providing accompanying `SWAGGER_UI_INIT_OAUTH` arguments

    - **Type:** string or null
    - **Required:** No, defaults to `/api.html`
    - **Example:** `''` (disabled)

### `SWAGGER_UI_INIT_OAUTH`

: Initialization options for the [Swagger UI OAuth2 configuration](https://swagger.io/docs/open-source-tools/swagger-ui/usage/oauth2/) on custom Swagger UI

    - **Type:** JSON object
    - **Required:** No, defaults to `null` (disabled)
    - **Example:** `{"clientId": "stac-auth-proxy", "usePkceWithAuthorizationCodeGrant": true}`

## CORS

These settings configure the CORS behavior when `PROXY_OPTIONS` is `false` (the default). They are ignored when `PROXY_OPTIONS` is `true`. See [Tips: CORS](tips.md#cors) for more details.

### `CORS_ALLOW_ORIGINS`

: Allowed origins for CORS requests

    - **Type:** comma-separated string
    - **Required:** No, defaults to `*`
    - **Example:** `http://localhost:3000,https://example.com`

### `CORS_ALLOW_METHODS`

: Allowed HTTP methods for CORS requests

    - **Type:** comma-separated string
    - **Required:** No, defaults to `*`
    - **Example:** `GET,POST,PUT,DELETE`

### `CORS_ALLOW_HEADERS`

: Allowed headers for CORS requests

    - **Type:** comma-separated string
    - **Required:** No, defaults to `*`
    - **Example:** `Content-Type,Authorization`

### `CORS_ALLOW_CREDENTIALS`

: Allow credentials (cookies, authorization headers) in CORS requests

    - **Type:** boolean
    - **Required:** No, defaults to `true`
    - **Example:** `false`, `1`, `True`

    > [!NOTE]
    > Defaults to `true` because the proxy's primary purpose is to enforce authentication, so frontends will be sending `Authorization` headers. When credentials are enabled with `CORS_ALLOW_ORIGINS=*`, the proxy automatically reflects the request's `Origin` header instead of sending a literal `*`, which is required by the [CORS specification](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS/Errors/CORSNotSupportingCredentials).

### `CORS_EXPOSE_HEADERS`

: Response headers exposed to the browser beyond the default CORS-safelisted headers

    - **Type:** comma-separated string
    - **Required:** No, defaults to `''` (none)
    - **Example:** `X-Custom-Header,Content-Range`

### `CORS_MAX_AGE`

: Maximum time (in seconds) the browser may cache preflight response results

    - **Type:** integer
    - **Required:** No, defaults to `600`
    - **Example:** `3600`

## Filtering

### `ITEMS_FILTER_CLS`

: CQL2 expression factor for item-level filtering

    - **Type:** JSON object with class configuration
    - **Required:** No, defaults to `null` (disabled)
    - **Example:** `stac_auth_proxy.filters:Opa`, `stac_auth_proxy.filters:Template`, `my_package:OrganizationFilter`

### `ITEMS_FILTER_ARGS`

: Positional arguments for CQL2 expression factor

    - **Type:** List of positional arguments used to initialize the class
    - **Required:** No, defaults to `[]`
    - **Example:** `["org1"]`

### `ITEMS_FILTER_KWARGS`

: Keyword arguments for CQL2 expression factor

    - **Type:** Dictionary of keyword arguments used to initialize the class
    - **Required:** No, defaults to `{}`
    - **Example:** `{"field_name": "properties.organization"}`

### `ITEMS_FILTER_PATH`

: Regex pattern used to identify request paths that require the application of the items filter

    - **Type:** Regex string
    - **Note:** Matched case-insensitively
    - **Required:** No, defaults to `^(/collections/([^/]+)/(items(/[^/]+)?|bulk_items)$|/search$)`
    - **Example:** `^(/collections/([^/]+)/(items(/[^/]+)?|bulk_items)$|/search$|/custom$)`

    > [!WARNING]
    > Requests to paths matched by neither `ITEMS_FILTER_PATH` nor `COLLECTIONS_FILTER_PATH` are proxied **unfiltered**. If your upstream exposes other endpoints that reveal records or statistics about them, such as aggregation (`/aggregate`, `/collections/{id}/aggregate`), collection search (e.g. `/collections-search`), or queryables (`/queryables`, `/collections/{id}/queryables`), extend these patterns to cover them or block those endpoints.

### `COLLECTIONS_FILTER_CLS`

: CQL2 expression factor for collection-level filtering

    - **Type:** JSON object with class configuration
    - **Required:** No, defaults to `null` (disabled)
    - **Example:** `stac_auth_proxy.filters:Opa`, `stac_auth_proxy.filters:Template`, `my_package:OrganizationFilter`

### `COLLECTIONS_FILTER_ARGS`

: Positional arguments for CQL2 expression factor

    - **Type:** List of positional arguments used to initialize the class
    - **Required:** No, defaults to `[]`
    - **Example:** `["org1"]`

### `COLLECTIONS_FILTER_KWARGS`

: Keyword arguments for CQL2 expression factor

    - **Type:** Dictionary of keyword arguments used to initialize the class
    - **Required:** No, defaults to `{}`
    - **Example:** `{"field_name": "properties.organization"}`

### `COLLECTIONS_FILTER_PATH`

: Regex pattern used to identify request paths that require the application of the collections filter

    - **Type:** Regex string
    - **Note:** Matched case-insensitively
    - **Required:** No, defaults to `^/collections(/[^/]+)?$`
    - **Example:** `^.*?/collections(/[^/]+)?$`
