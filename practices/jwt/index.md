# jwt

* [Check token revocation before access](check-token-revocation-before-access.md) - Where immediate invalidation is needed, check current status or a denylist until token expiry.
* [Constrain token verification algorithms](constrain-token-verification-algorithms.md) - Configure allowed algorithms and key types independently of the token.
* [Keep sensitive claims out of readable tokens](keep-sensitive-claims-out-of-readable-tokens.md) - Inspect decoded claims and remove unnecessary private data.
* [Restrict token verification key sources](restrict-token-verification-key-sources.md) - Resolve keys only from configured issuer trust stores and reject unapproved key locations.
* [Separate token validation profiles](separate-token-validation-profiles.md) - Check token type and required claims per endpoint.
