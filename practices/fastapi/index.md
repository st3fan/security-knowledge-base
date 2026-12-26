# fastapi

* [Keep blocking work off asynchronous handlers](keep-blocking-work-off-asynchronous-handlers.md) - Trace blocking calls to worker execution and test responsiveness during a slow request.
* [Reject unexpected model fields](reject-unexpected-model-fields.md) - Check request models forbid extras and reject client-supplied administrative properties.
* [Require router authorization dependencies](require-router-authorization-dependencies.md) - Inspect router defaults and verify protected routes require both authenticated identity and necessary scopes.
* [Separate API output models](separate-api-output-models.md) - Review response model declarations and assert secret fields never appear in serialized output.
* [Verify extracted bearer tokens](verify-extracted-bearer-tokens.md) - Trace each extracted token to signature, issuer, audience and expiry checks before constructing the principal.
