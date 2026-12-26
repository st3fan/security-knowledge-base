# code-review

* [Distinguish encoding from confidentiality](distinguish-encoding-from-confidentiality.md) - Trace the transformation protecting private data and verify an actual confidentiality control exists where secrecy is required.
* [Distinguish serialization from sanitization](distinguish-serialization-from-sanitization.md) - Verify the receiver validates decoded data and applies the correct protection for its eventual use.
* [Map encryption boundaries through intermediaries](map-encryption-boundaries-through-intermediaries.md) - Trace decryption points between endpoints.
* [Prioritize review by threat and change scope](prioritize-review-by-threat-and-change-scope.md) - Identify changed assets, callers and downstream consumers before choosing manual review paths.
* [Review business logic across entry points](review-business-logic-across-entry-points.md) - Map the business invariant to every writer and test a negative case for each alternate route.
* [Separate identity proof from permission checks](separate-identity-proof-from-permission-checks.md) - Identify the authenticated principal and locate the distinct decision authorizing that principal’s action on the resource.
* [Trace untrusted data from source to sink](trace-untrusted-data-from-source-to-sink.md) - Follow each input through transformations and record which check protects the final interpreter or privileged call.
