# microservices

* [Correlate service activity across requests](correlate-service-activity-across-requests.md) - Verify a request can be traced across service boundaries without exposing credentials.
* [Document asynchronous trust boundaries](document-asynchronous-trust-boundaries.md) - Record each producer, broker and consumer with authentication and data flows.
* [Document service access to storage](document-service-access-to-storage.md) - Record which service reads or changes each store and compare declared access with effective grants.
* [Map services to sensitive assets](map-services-to-sensitive-assets.md) - Inventory application and infrastructure services, stores and queues with the data handled by each.
* [Minimize propagated identity attributes](minimize-propagated-identity-attributes.md) - Compare forwarded attributes with each recipient’s authorization needs and omit unrelated profile fields.
* [Strip untrusted identity headers](strip-untrusted-identity-headers.md) - Check the proxy removes externally supplied identity fields and sets them only from verified claims.
* [Validate identity at each service boundary](validate-identity-at-each-service-boundary.md) - Check the consuming service validates issuer, audience, authenticity and validity period before accepting identity.
