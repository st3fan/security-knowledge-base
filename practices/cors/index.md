# cors

* [Enforce authorization independently of CORS](enforce-authorization-independently-of-cors.md) - Request protected data without an Origin header and verify server-side permissions still apply.
* [Match complete allowed origins](match-complete-allowed-origins.md) - Compare scheme, hostname and port against explicit HTTPS origins.
* [Minimize preflight grants](minimize-preflight-grants.md) - Compare allowed methods and headers with each route’s actual cross-origin requirements.
* [Restrict credentialed cross-origin reads](restrict-credentialed-cross-origin-reads.md) - Enable credential sharing only on endpoints that require it and only for specifically trusted callers.
* [Vary cached responses by origin](vary-cached-responses-by-origin.md) - For dynamic origin responses verify `Vary: Origin` and test cache hits from two distinct origins.
