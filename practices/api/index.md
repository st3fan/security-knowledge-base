# api

* [Authenticate webhook deliveries over original bytes](authenticate-webhook-deliveries-over-original-bytes.md) - Verify the provider signature over its specified raw input before parsing or applying side effects.
* [Compare API contracts with enforced permissions](compare-api-contracts-with-enforced-permissions.md) - Generate authorization test cases from the API description and verify protected operations reject missing or inappropriate credentials.
* [Deduplicate event delivery atomically](deduplicate-event-delivery-atomically.md) - Persist the provider’s stable event identifier with the resulting state change.
* [Isolate administrative API endpoints](isolate-administrative-api-endpoints.md) - Inspect ingress rules and confirm administrative operations require restricted access even when paths are known.
* [Keep credentials out of request URLs](keep-credentials-out-of-request-urls.md) - Inspect clients and API examples for credentials in paths or query parameters.
* [Reject stale webhook deliveries](reject-stale-webhook-deliveries.md) - Verify a signed timestamp within the allowed tolerance and reject invalid freshness evidence.
* [Restrict HTTP methods per endpoint](restrict-http-methods-per-endpoint.md) - Allow only required verbs and verify unsupported ones return method-not-allowed without side effects.
* [Rotate webhook secrets without indefinite overlap](rotate-webhook-secrets-without-indefinite-overlap.md) - Check the transition window and verify the verifier stops accepting the previous secret at its end.
* [Validate request media types](validate-request-media-types.md) - Reject unsupported content types before dispatching to the parser.
* [Validate service messages against a trusted schema](validate-service-messages-against-a-trusted-schema.md) - Check the receiving endpoint enforces local schema constraints before acting on message fields.
* [Verify message integrity across intermediaries](verify-message-integrity-across-intermediaries.md) - Where end-to-end integrity is required verify the recipient authenticates the relevant message elements before processing.
