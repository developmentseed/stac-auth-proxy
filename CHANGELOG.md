# Changelog

## [1.4.1](https://github.com/developmentseed/stac-auth-proxy/compare/v1.4.0...v1.4.1) (2026-12-15)


### Bug Fixes

* **docker:** apply Debian security updates in the runtime image ([73a737f](https://github.com/developmentseed/stac-auth-proxy/commit/73a737f386fa50e23ec1a0cdad4f9156be65ffce))

## [1.4.0](https://github.com/developmentseed/stac-auth-proxy/compare/v1.3.1...v1.4.0) (2026-11-19)


### Features

* add OIDC_ISSUER setting to override the expected token issuer ([#226](https://github.com/developmentseed/stac-auth-proxy/issues/226)) ([908b731](https://github.com/developmentseed/stac-auth-proxy/commit/908b731ad696f0636968c86583e06350f2b5a77a))


### Bug Fixes

* answer 403, not 404, when a write is refused on a record the caller can read ([#259](https://github.com/developmentseed/stac-auth-proxy/issues/259)) ([b5fc30c](https://github.com/developmentseed/stac-auth-proxy/commit/b5fc30ce71477c6177d2580abf90e9d5d49ce88a))
* **deps:** bump certifi to 2026.10.23 (GHSA-6q48-6c7w-9gw2) ([#228](https://github.com/developmentseed/stac-auth-proxy/issues/228)) ([2185853](https://github.com/developmentseed/stac-auth-proxy/commit/218585381d01ce0276c4303a2c9cfaf7c7a61ffd))
* **deps:** bump mkdocstrings to 1.0.8 for pymdown-extensions 12 compat ([80eebe3](https://github.com/developmentseed/stac-auth-proxy/commit/80eebe3de58bd30f15ccf0cf96474e647e5dcf5f))
* **docker:** remove pip from the runtime image ([#248](https://github.com/developmentseed/stac-auth-proxy/issues/248)) ([4001939](https://github.com/developmentseed/stac-auth-proxy/commit/4001939994f7fe90fcb706ce43de8b3e3d9ce385))
* drop the upstream Content-Length when the proxy decompresses the body ([#221](https://github.com/developmentseed/stac-auth-proxy/issues/221)) ([4fe1547](https://github.com/developmentseed/stac-auth-proxy/commit/4fe154781665dfa07910902f9211fb1f945c34a1))
* return 502, not 500, when a CQL2 filter fails to parse ([#243](https://github.com/developmentseed/stac-auth-proxy/issues/243)) ([67422ff](https://github.com/developmentseed/stac-auth-proxy/commit/67422ff00f6962032f15a45d37715dd9d9851c11))


### Performance Improvements

* compile the CQL2 schema once, not per request (85 -&gt; 4500 req/s, p99 195 -&gt; 5 ms) ([#231](https://github.com/developmentseed/stac-auth-proxy/issues/231)) ([8d37c40](https://github.com/developmentseed/stac-auth-proxy/commit/8d37c40ad498231038fcf149ffaeca51c167f2d6))


### Documentation

* warn that endpoints outside the filter paths are unfiltered ([#215](https://github.com/developmentseed/stac-auth-proxy/issues/215)) ([6a7289e](https://github.com/developmentseed/stac-auth-proxy/commit/6a7289ea6c3731636c3e127f1c2ff8bbd08cfbb6))

## [1.3.1](https://github.com/developmentseed/stac-auth-proxy/compare/v1.3.0...v1.3.1) (2026-10-25)


### Bug Fixes

* **deps:** require brotli&gt;=1.2.1 (CVE-2026-111497) ([#224](https://github.com/developmentseed/stac-auth-proxy/issues/224)) ([bbc8f0b](https://github.com/developmentseed/stac-auth-proxy/commit/bbc8f0ba1b9b9b3b19afb6e2aa611fe0a7aad69a))

## [1.3.0](https://github.com/developmentseed/stac-auth-proxy/compare/v1.2.0...v1.3.0) (2026-10-06)


### Features

* add HTTPException handling in CQL2BuildFilter middleware ([#202](https://github.com/developmentseed/stac-auth-proxy/issues/202)) ([5aeee7c](https://github.com/developmentseed/stac-auth-proxy/commit/5aeee7c473f053485c7f33ad91b0590b7a8ea4a5))
* **helm:** add servicemonitor support. ([#209](https://github.com/developmentseed/stac-auth-proxy/issues/209)) ([979ceda](https://github.com/developmentseed/stac-auth-proxy/commit/979ceda352a3e5611a41096b4b5cc9c4b07a68b5))


### Bug Fixes

* allow queryables endpoints for collections ([#204](https://github.com/developmentseed/stac-auth-proxy/issues/204)) ([8b3d3c9](https://github.com/developmentseed/stac-auth-proxy/commit/8b3d3c96eeaee4e2ed045f329e20a95738ce41ac))
* allow text in json response for CQl2RewriteLinksFilterMiddleware ([#205](https://github.com/developmentseed/stac-auth-proxy/issues/205)) ([e55d85f](https://github.com/developmentseed/stac-auth-proxy/commit/e55d85ff99e9276e573c125844f6221595475cd7))
* fetch existing record in-process for transaction validation ([#214](https://github.com/developmentseed/stac-auth-proxy/issues/214)) ([3ffdd1d](https://github.com/developmentseed/stac-auth-proxy/commit/3ffdd1dcbf904e5c819b8e04bd1b52556db89d20))
* keep headers from HTTPException responses built by middleware ([#212](https://github.com/developmentseed/stac-auth-proxy/issues/212)) ([bd13264](https://github.com/developmentseed/stac-auth-proxy/commit/bd1326400db9e9f4f518e9866435a23cadb7602c))
* key OPA filter cache on full request context, not just Authorization (GHSA-rm58-963w-252r) ([2a1c989](https://github.com/developmentseed/stac-auth-proxy/commit/2a1c9895da4a614c880f0ece791ab48077d9b23b))
* normalize root_path_skip_prefixes in ProcessLinksMiddleware ([#199](https://github.com/developmentseed/stac-auth-proxy/issues/199)) ([1193600](https://github.com/developmentseed/stac-auth-proxy/commit/1193600f3bb6961493c64b56fe5b1ed73fe33944))
* reject ambiguous request paths before path-based checks (GHSA-c42p-7w4w-p877) ([2a1c989](https://github.com/developmentseed/stac-auth-proxy/commit/2a1c9895da4a614c880f0ece791ab48077d9b23b))
* update reverse_proxy.py to return correct status code for upstream request timeout ([#210](https://github.com/developmentseed/stac-auth-proxy/issues/210)) ([be008ba](https://github.com/developmentseed/stac-auth-proxy/commit/be008baadf593e24893d3d411f2f6426e9d60122))
* URL-encode query string values when injecting CQL2 filter (GHSA-c2p2-r6vx-2qc8) ([2a1c989](https://github.com/developmentseed/stac-auth-proxy/commit/2a1c9895da4a614c880f0ece791ab48077d9b23b))


### Documentation

* add security policy ([#218](https://github.com/developmentseed/stac-auth-proxy/issues/218)) ([ed3a6d7](https://github.com/developmentseed/stac-auth-proxy/commit/ed3a6d75deb1324bd4c7f5112b3ff621d767ad4e))

## [1.2.0](https://github.com/developmentseed/stac-auth-proxy/compare/v1.1.1...v1.2.0) (2026-07-23)


### Features

* add optional prometheus metrics endpoint. ([#186](https://github.com/developmentseed/stac-auth-proxy/issues/186)) ([6825f23](https://github.com/developmentseed/stac-auth-proxy/commit/6825f236d520b7a74bd891e2b7a5d0d8f1836ca5))


### Bug Fixes

* add ROOT_PATH_SKIP_PREFIXES to exempt sibling-service links from root_path rewriting  2 ([#198](https://github.com/developmentseed/stac-auth-proxy/issues/198)) ([349986b](https://github.com/developmentseed/stac-auth-proxy/commit/349986bd2d97eba709ef8743735610aea5180afa))
* allow , delimited string in configuration ([#191](https://github.com/developmentseed/stac-auth-proxy/issues/191)) ([df530a2](https://github.com/developmentseed/stac-auth-proxy/commit/df530a2023a40a85e91aa0d0ea5785e002387201))
* allow Any type for classInput ([#182](https://github.com/developmentseed/stac-auth-proxy/issues/182)) ([56aa3f5](https://github.com/developmentseed/stac-auth-proxy/commit/56aa3f518fcbe4f131911167eaf3babf17578eff))
* configurable upstream timeout. ([#174](https://github.com/developmentseed/stac-auth-proxy/issues/174)) ([533bac6](https://github.com/developmentseed/stac-auth-proxy/commit/533bac60e0157a859a0e91f03d2d48f9b89b89e4))
* **helm:** make health path take root path into account. ([#189](https://github.com/developmentseed/stac-auth-proxy/issues/189)) ([5236a0e](https://github.com/developmentseed/stac-auth-proxy/commit/5236a0e9930ebe4e8a20f5e4af1e5fc6e09262e8))
* publish helm chart only on release ([#178](https://github.com/developmentseed/stac-auth-proxy/issues/178)) ([c89f650](https://github.com/developmentseed/stac-auth-proxy/commit/c89f650b9c4dadec2d5ad866b16d2411f5e6ed1e))
* **tests:** fix flaky health-check retry test caused by global asyncio.sleep patch ([#193](https://github.com/developmentseed/stac-auth-proxy/issues/193)) ([fec33b6](https://github.com/developmentseed/stac-auth-proxy/commit/fec33b6b2df2fda2800228712c734c550debfe9d))

## [1.1.1](https://github.com/developmentseed/stac-auth-proxy/compare/v1.1.0...v1.1.1) (2026-05-27)


### Bug Fixes

* bump versions of fastapi + starlette ([#170](https://github.com/developmentseed/stac-auth-proxy/issues/170)) ([52eae09](https://github.com/developmentseed/stac-auth-proxy/commit/52eae097a54c2407d3510a2b1265311a2a0327a3))

## [1.1.0](https://github.com/developmentseed/stac-auth-proxy/compare/v1.0.3...v1.1.0) (2026-05-22)


### Features

* **auth-extension:** annotate links with auth:refs if ([#138](https://github.com/developmentseed/stac-auth-proxy/issues/138)) ([2109a4b](https://github.com/developmentseed/stac-auth-proxy/commit/2109a4bcff9ff34ef7bb6d1ea40a76eacbe8c71e))
* **helm:** add horizontal scaling (hpa) support. ([#163](https://github.com/developmentseed/stac-auth-proxy/issues/163)) ([ce6c245](https://github.com/developmentseed/stac-auth-proxy/commit/ce6c2455366651155f84063f991db069dc8826e6))


### Bug Fixes

* **auth-extension:** support root_paths ([c9dc496](https://github.com/developmentseed/stac-auth-proxy/commit/c9dc49674c91ded8e341fb1b7a6c1a80033c71ae))
* ensure POST request CQL2 filter persists in links ([#164](https://github.com/developmentseed/stac-auth-proxy/issues/164)) ([543534d](https://github.com/developmentseed/stac-auth-proxy/commit/543534d5ad9cc50410d68d5d00a18ca5f1715877))

## [1.0.3](https://github.com/developmentseed/stac-auth-proxy/compare/v1.0.2...v1.0.3) (2026-03-28)


### Bug Fixes

* **auth-extension:** consider link method when adding auth:refs ([158f507](https://github.com/developmentseed/stac-auth-proxy/commit/158f50756ffb44086eb872b427c46e8101518c50))
* disable server reload by default ([c109801](https://github.com/developmentseed/stac-auth-proxy/commit/c1098010e02b301041f05ad5401ab6a514366c85)), closes [#142](https://github.com/developmentseed/stac-auth-proxy/issues/142)
* **helm:** add liveliness and readiness probes to helm chart ([#143](https://github.com/developmentseed/stac-auth-proxy/issues/143)) ([ba55f64](https://github.com/developmentseed/stac-auth-proxy/commit/ba55f645944af6fda571d22161738baeb81c43a1))
* **lifespan:** handle gateway errors on server health checks ([4e00c0e](https://github.com/developmentseed/stac-auth-proxy/commit/4e00c0e2952c7c368802cd41ca67c9e3cc4ec5f2)), closes [#141](https://github.com/developmentseed/stac-auth-proxy/issues/141)

## [1.0.2](https://github.com/developmentseed/stac-auth-proxy/compare/v1.0.1...v1.0.2) (2026-03-03)


### Bug Fixes

* update link transformation logic to prevent duplicate root_path in responses ([a71bd8e](https://github.com/developmentseed/stac-auth-proxy/commit/a71bd8e68c047d3a8feb51805cd2dde6775d45d5))

## [1.0.1](https://github.com/developmentseed/stac-auth-proxy/compare/v1.0.0...v1.0.1) (2026-02-21)


### Bug Fixes

* ensure openapi spec demonstrates auth when cql2 filters apply ([#135](https://github.com/developmentseed/stac-auth-proxy/issues/135)) ([7310cee](https://github.com/developmentseed/stac-auth-proxy/commit/7310ceef462afadbc0a361211011549505aace94))
* support filtering bulk item creation ([2c4a791](https://github.com/developmentseed/stac-auth-proxy/commit/2c4a791b9dc6d21a99722da73af8c4623a6470c5))


### Documentation

* **record-level-auth:** add filter factory guidance ([47c4e68](https://github.com/developmentseed/stac-auth-proxy/commit/47c4e6820501992ea1dc96dc7c8575a786dfd58e))

## [1.0.0](https://github.com/developmentseed/stac-auth-proxy/compare/v0.11.1...v1.0.0) (2026-02-19)


### Features

* handle CORS by default ([#133](https://github.com/developmentseed/stac-auth-proxy/issues/133)) ([4c49b95](https://github.com/developmentseed/stac-auth-proxy/commit/4c49b955d73276fe5d995f1cd742e6f202834f7a))
* **helm:** add extraContainers in helm-chart ([#132](https://github.com/developmentseed/stac-auth-proxy/issues/132)) ([e0acecb](https://github.com/developmentseed/stac-auth-proxy/commit/e0acecb56cf4d74e3226d50bd7e3e306ac9d6609))
* validate transaction requests with CQL2 filters ([#131](https://github.com/developmentseed/stac-auth-proxy/issues/131)) ([254bd82](https://github.com/developmentseed/stac-auth-proxy/commit/254bd82576f09b0dab63f6c75ee8725ab1962879)), closes [#21](https://github.com/developmentseed/stac-auth-proxy/issues/21) [#22](https://github.com/developmentseed/stac-auth-proxy/issues/22)

> [!IMPORTANT]
> Previously, filters only applied to _read_ requests but they now also apply to _create/update/delete_ requests. If upgrading from v0.* and using record-level auth, ensure that your CQL2 filter factories are built to support both read and edit requests.


### Bug Fixes

* **jinja2:** use sandboxed environment ([504074f](https://github.com/developmentseed/stac-auth-proxy/commit/504074f9bf5cb17129ad38261d5bb499daced8b4))
* remove helm chart auth options. ([#126](https://github.com/developmentseed/stac-auth-proxy/issues/126)) ([42015b3](https://github.com/developmentseed/stac-auth-proxy/commit/42015b399938fc92589e8b377352420da9bc217c))
* stac-fastapi health checks. ([#128](https://github.com/developmentseed/stac-auth-proxy/issues/128)) ([42db5ef](https://github.com/developmentseed/stac-auth-proxy/commit/42db5efdb8d50c7a699640176673412371bc8d82))

## [0.11.1](https://github.com/developmentseed/stac-auth-proxy/compare/v0.11.0...v0.11.1) (2026-01-13)


### Features

* Add helm chart auth options. ([#118](https://github.com/developmentseed/stac-auth-proxy/issues/118)) ([cfae34b](https://github.com/developmentseed/stac-auth-proxy/commit/cfae34b5a3a50596dc2ba13bd51cc96144e78d80))
* Add helm README.md and unit tests ([#117](https://github.com/developmentseed/stac-auth-proxy/issues/117)) ([74a1bc8](https://github.com/developmentseed/stac-auth-proxy/commit/74a1bc8e361cbc85bb48dff4fc4019b2ad8d196d))


### Bug Fixes

* Enhance type safety in middleware and utility functions ([#122](https://github.com/developmentseed/stac-auth-proxy/issues/122)) ([52cdd0e](https://github.com/developmentseed/stac-auth-proxy/commit/52cdd0eaf8eb0c98cdb4c18d54c2d23979e5d72a))
* Helm chart and app version mismatch. ([#120](https://github.com/developmentseed/stac-auth-proxy/issues/120)) ([7998675](https://github.com/developmentseed/stac-auth-proxy/commit/79986751390ae243dee565b2b273d8d67aab5ba5))
* Make docker image to run as non-root. ([#116](https://github.com/developmentseed/stac-auth-proxy/issues/116)) ([35e06f3](https://github.com/developmentseed/stac-auth-proxy/commit/35e06f3c4fe518c02ab269724ae5c41f3f60ae04))
* Skip CQL2 filter build for OPTIONS requests ([#123](https://github.com/developmentseed/stac-auth-proxy/issues/123)) ([6ee043e](https://github.com/developmentseed/stac-auth-proxy/commit/6ee043e5742d876df4fc34e63e538ae83997f8a1)), closes [#110](https://github.com/developmentseed/stac-auth-proxy/issues/110)


### Documentation

* temporarily disable starlette docstrings ([c4fd9e0](https://github.com/developmentseed/stac-auth-proxy/commit/c4fd9e07d3a03b0b77bdf1621f0402241a0c5ac2))


### Miscellaneous Chores

* release 0.11.1 ([976dfab](https://github.com/developmentseed/stac-auth-proxy/commit/976dfaba7bf01287045298e4834388f9fa6b1f45))

## [0.11.0](https://github.com/developmentseed/stac-auth-proxy/compare/v0.10.1...v0.11.0) (2025-12-15)


### Bug Fixes

* **auth:** Authentication failures now return 401 instead of 403
* **auth:** correct HTTP status codes for authentication and authorization failures ([#108](https://github.com/developmentseed/stac-auth-proxy/issues/108)) ([17227e4](https://github.com/developmentseed/stac-auth-proxy/commit/17227e447c188d73426ed1771cc45d95b141a4e9))
* Ensure x-forwarded-port header is used in Forwarded header ([#115](https://github.com/developmentseed/stac-auth-proxy/issues/115)) ([78525b1](https://github.com/developmentseed/stac-auth-proxy/commit/78525b131b259748e00df1e38c54fb152414da4d))

## [0.10.1](https://github.com/developmentseed/stac-auth-proxy/compare/v0.10.0...v0.10.1) (2025-12-03)


### Features

* **helm:** Add support for initContainers. ([#104](https://github.com/developmentseed/stac-auth-proxy/issues/104)) ([a7ca408](https://github.com/developmentseed/stac-auth-proxy/commit/a7ca408b73379cd75980f005a5e2fac2d815b700))


### Bug Fixes

* **lifespan:** allow endpoints that don't support trailing slashes ([2e6e24b](https://github.com/developmentseed/stac-auth-proxy/commit/2e6e24b9b39ce9bf06b6416ea639b0f610754682))


### Documentation

* Remove unused import of 'Expr' from record-level-auth ([4f86e7b](https://github.com/developmentseed/stac-auth-proxy/commit/4f86e7bb5a9306ba90584c86efb3017a96bb57fc))

## [0.10.0](https://github.com/developmentseed/stac-auth-proxy/compare/v0.9.2...v0.10.0) (2025-10-14)


### Features

* skip json middleware based on response data type ([#103](https://github.com/developmentseed/stac-auth-proxy/issues/103)) ([16b05c3](https://github.com/developmentseed/stac-auth-proxy/commit/16b05c3c201e04b2027c6a7ef632477febdbecfb))
* support customizing port when running as a module ([9a18c49](https://github.com/developmentseed/stac-auth-proxy/commit/9a18c49f74695dfdde516f6554a6bb6f6244937c))


### Documentation

* **config:** add admonitions for more details ([40444cf](https://github.com/developmentseed/stac-auth-proxy/commit/40444cf2cfdd6cb8e660ecd35ce5f03055ca3f7e))
* **config:** cleanup formatting ([8a82d3d](https://github.com/developmentseed/stac-auth-proxy/commit/8a82d3d99156cf046d35e04278e78b33fe861899))
* update tips to describe non-upstream URL ([ebadd52](https://github.com/developmentseed/stac-auth-proxy/commit/ebadd52fd050543906f3a6c61b110900de62b330))

## [0.9.2](https://github.com/developmentseed/stac-auth-proxy/compare/v0.9.1...v0.9.2) (2025-09-08)


### Bug Fixes

* improve link processing ([#95](https://github.com/developmentseed/stac-auth-proxy/issues/95)) ([e52b5a9](https://github.com/developmentseed/stac-auth-proxy/commit/e52b5a972539232da4fc0a74b3a8abad7579f41e))
* properly return error on invalid CQL2 filters ([5c5c856](https://github.com/developmentseed/stac-auth-proxy/commit/5c5c8562dc32994c6748f53f80ed101725962f9d))


### Documentation

* enhance middleware stack documentation with detailed descriptions and execution order ([06b51cb](https://github.com/developmentseed/stac-auth-proxy/commit/06b51cb8a48801d71f01aa1c433516e4832bcfcc))
* update filter class path syntax ([a7f5b1b](https://github.com/developmentseed/stac-auth-proxy/commit/a7f5b1b81606ae33e67cb6a98627367600d1e0db))

## [0.9.1](https://github.com/developmentseed/stac-auth-proxy/compare/v0.9.0...v0.9.1) (2025-09-04)


### Bug Fixes

* **openapi:** remove upstream servers ([#90](https://github.com/developmentseed/stac-auth-proxy/issues/90)) ([b54059b](https://github.com/developmentseed/stac-auth-proxy/commit/b54059bbdebd32078e9272701fa753e4a7e0f4ed)), closes [#74](https://github.com/developmentseed/stac-auth-proxy/issues/74)

## [0.9.0](https://github.com/developmentseed/stac-auth-proxy/compare/v0.8.0...v0.9.0) (2025-09-03)


### Features

* make use of Server-Timing header ([c894026](https://github.com/developmentseed/stac-auth-proxy/commit/c8940260cbe69bdc7868f16f5c8a76f9ae29b9d6)), closes [#69](https://github.com/developmentseed/stac-auth-proxy/issues/69)
* remove applied filters on response links ([#67](https://github.com/developmentseed/stac-auth-proxy/issues/67)) ([2b2b224](https://github.com/developmentseed/stac-auth-proxy/commit/2b2b22459c0e577b5a1d5d1e04c7de406d074a99)), closes [#64](https://github.com/developmentseed/stac-auth-proxy/issues/64)


### Bug Fixes

* **middleware:** enhance JSON parsing error handling ([#73](https://github.com/developmentseed/stac-auth-proxy/issues/73)) ([daf5d09](https://github.com/developmentseed/stac-auth-proxy/commit/daf5d095660ebe2401200fed1399168afe23e717)), closes [#72](https://github.com/developmentseed/stac-auth-proxy/issues/72)
* retain proxy headers when behind proxy ([#88](https://github.com/developmentseed/stac-auth-proxy/issues/88)) ([74780f0](https://github.com/developmentseed/stac-auth-proxy/commit/74780f02e47963eb04be01a285895049a0cb1da3))

## [0.8.0](https://github.com/developmentseed/stac-auth-proxy/compare/v0.7.1...v0.8.0) (2025-08-16)


### Features

* add `configure_app` for applying middleware to existing FastAPI applications ([#85](https://github.com/developmentseed/stac-auth-proxy/issues/85)) ([3c5cf69](https://github.com/developmentseed/stac-auth-proxy/commit/3c5cf694c26520fd141faf84c23fe621413e244e))
* add aws lambda handler ([#81](https://github.com/developmentseed/stac-auth-proxy/issues/81)) ([214de02](https://github.com/developmentseed/stac-auth-proxy/commit/214de02301b909347e847c66c7e12b88ba74fdea))
* add configurable audiences ([#83](https://github.com/developmentseed/stac-auth-proxy/issues/83)) ([58d05ea](https://github.com/developmentseed/stac-auth-proxy/commit/58d05ea665c48cc86e4774e2e7337b7ad277ab2f))
* **config:** expand default endpoints ([#79](https://github.com/developmentseed/stac-auth-proxy/issues/79)) ([6718991](https://github.com/developmentseed/stac-auth-proxy/commit/67189917c2b38620dc92fb7836d25b68901f59ae))


### Documentation

* add changelog ([5710853](https://github.com/developmentseed/stac-auth-proxy/commit/57108531a5259f0d5db81a449e9b2246b2f0a522))
* add version badges to README ([d962230](https://github.com/developmentseed/stac-auth-proxy/commit/d9622300275f4488cf1cda90a60f2f4ee013aa69))
* **architecture:** add data filtering diagrams ([48afd7e](https://github.com/developmentseed/stac-auth-proxy/commit/48afd7e353144b98e5b97bfc87cc067f34933634))
* build out separate documentation website ([#78](https://github.com/developmentseed/stac-auth-proxy/issues/78)) ([6c9b6ba](https://github.com/developmentseed/stac-auth-proxy/commit/6c9b6ba15c63a39410a71cac13de87daa84284f3))
* **cicd:** correct filename in deploy-mkdocs workflow ([5f00eca](https://github.com/developmentseed/stac-auth-proxy/commit/5f00eca440926652d4bb7abcf20748aac96e16bb))
* **cicd:** fix deploy step ([5178b92](https://github.com/developmentseed/stac-auth-proxy/commit/5178b92b189a8af8aff6ed923b312a494b03b573))
* **deployment:** Add details of deploying STAC Auth Proxy ([aaf3802](https://github.com/developmentseed/stac-auth-proxy/commit/aaf3802ed97096ffb1233875b1be59230da2a043))
* describe installation via pip ([bfb9ca8](https://github.com/developmentseed/stac-auth-proxy/commit/bfb9ca8e20fa86d248e9c5c375eb18359206761b))
* **docker:** Add OpenSearch backend stack to docker-compose ([#71](https://github.com/developmentseed/stac-auth-proxy/issues/71)) ([d779321](https://github.com/developmentseed/stac-auth-proxy/commit/d779321e992b0ae724520a38d3353cd7bbb07fcf))
* fix getting started link ([8efe5e5](https://github.com/developmentseed/stac-auth-proxy/commit/8efe5e5d6c449d91b2f957bad259649008bcc308))
* **tips:** add details about CORS configuration ([#84](https://github.com/developmentseed/stac-auth-proxy/issues/84)) ([fc1e217](https://github.com/developmentseed/stac-auth-proxy/commit/fc1e2173e778f148f4f23cabe19611eb43c2df6a))
* **user-guide:** Add record-level auth section ([89377c6](https://github.com/developmentseed/stac-auth-proxy/commit/89377c6e23b3d21751b08eceb0dd222f8217663a))
* **user-guide:** Add route-level auth user guide ([#80](https://github.com/developmentseed/stac-auth-proxy/issues/80)) ([a840234](https://github.com/developmentseed/stac-auth-proxy/commit/a84023431634f933db965d09632736d55b3d26e8))
* **user-guide:** create getting-started section ([6ba081e](https://github.com/developmentseed/stac-auth-proxy/commit/6ba081ef174d529a2341058d262f324b6354819a))
* **user-guide:** fix configuration links ([11a5d28](https://github.com/developmentseed/stac-auth-proxy/commit/11a5d28756057e868d731d72ca3174e613f1a474))
* **user-guide:** fix tips file ref ([2d5d2ac](https://github.com/developmentseed/stac-auth-proxy/commit/2d5d2ac511fc304e8d88cae1567fb065c0316b4d))
* **user-guide:** formatting ([8ed08bc](https://github.com/developmentseed/stac-auth-proxy/commit/8ed08bc0713c816dbb0af336f147a62756114ffc))
* **user-guide:** Mention row-level authorization ([5fbd5df](https://github.com/developmentseed/stac-auth-proxy/commit/5fbd5dff311518684b566b6837a835ee1b753962))
* **user-guide:** Move configuration & installation to user guide ([170f001](https://github.com/developmentseed/stac-auth-proxy/commit/170f0015a6349cfdd45b7ea13464082128f70b7b))
* **user-guide:** Mv tips to user-guide ([d829800](https://github.com/developmentseed/stac-auth-proxy/commit/d829800fa838cb34a977e135e7576e4dc0ea03b7))
* **user-guide:** Reword authentication to authorization ([37fa12d](https://github.com/developmentseed/stac-auth-proxy/commit/37fa12d315ba6bd0f01a41cf906510a9f149e88b))

## [0.7.1](https://github.com/developmentseed/stac-auth-proxy/compare/v0.7.0...v0.7.1) (2025-07-31)


### Bug Fixes

* ensure OPTIONS requests are sent upstream without auth check ([#76](https://github.com/developmentseed/stac-auth-proxy/issues/76)) ([855183a](https://github.com/developmentseed/stac-auth-proxy/commit/855183a7ccf0331d772cb91411b8dca905b05181)), closes [#75](https://github.com/developmentseed/stac-auth-proxy/issues/75)
* process links w/o the prefix ([#70](https://github.com/developmentseed/stac-auth-proxy/issues/70)) ([8a09873](https://github.com/developmentseed/stac-auth-proxy/commit/8a098737ad578f37c10e65e3ef99b0de2c03a358))


### Documentation

* update middleware descriptions ([d3d3769](https://github.com/developmentseed/stac-auth-proxy/commit/d3d3769593052900cf56c64b26962605cf3e48e5))

## [0.7.0](https://github.com/developmentseed/stac-auth-proxy/compare/v0.6.1...v0.7.0) (2025-07-19)


### Features

* **config:** add root path GET requests to default public endpoints ([#62](https://github.com/developmentseed/stac-auth-proxy/issues/62)) ([59c6a97](https://github.com/developmentseed/stac-auth-proxy/commit/59c6a9740cf5cbcf43aaf5b556c37714db40ada7))

## [0.6.1](https://github.com/developmentseed/stac-auth-proxy/compare/0.6.0...v0.6.1) (2025-07-18)


### Bug Fixes

* fix status check for 2xx responses ([#59](https://github.com/developmentseed/stac-auth-proxy/issues/59)) ([5b03cb3](https://github.com/developmentseed/stac-auth-proxy/commit/5b03cb35e6fb7a10cd51e0fcd1ab86d4bb4292cc))


### Documentation

* add illustration for appying filters on non-filter compliant endpoints ([1a75550](https://github.com/developmentseed/stac-auth-proxy/commit/1a75550c56dcf39a316fce7b9f8c27689e5efc6e))
* prefer headings over nested list ([447a13d](https://github.com/developmentseed/stac-auth-proxy/commit/447a13d0ff4639d95e02009695d6fac62821c7c3))
