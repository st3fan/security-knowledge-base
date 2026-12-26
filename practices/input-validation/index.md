# input-validation

* [Bind requests to dedicated input objects](bind-requests-to-dedicated-input-objects.md) - Use operation-specific request types exposing only permitted fields and map them explicitly to domain changes.
* [Bound regular expression work](bound-regular-expression-work.md) - Limit length before matching and measure near-miss handling for the accepted maximum.
* [Normalize Unicode before validation](normalize-unicode-before-validation.md) - Apply a consistent normalization policy before character checks and test equivalent forms.
* [Reject line breaks in response header values](reject-line-breaks-in-response-header-values.md) - Use header APIs that reject carriage returns and line feeds.
* [Trust forwarded headers only from known proxies](trust-forwarded-headers-only-from-known-proxies.md) - Check the immediate peer against configured proxies and discard untrusted forwarded values.
* [Validate semantic relationships after parsing](validate-semantic-relationships-after-parsing.md) - Test inconsistent values such as an end date before its start after type checks succeed.
* [Validate server-side against allowed values](validate-server-side-against-allowed-values.md) - Submit a value outside the interface’s selectable set and verify rejection before processing.
