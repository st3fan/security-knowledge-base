# threat-modeling

* [Assign a response to each material threat](assign-a-response-to-each-material-threat.md) - Record the selected mitigation or risk decision and a responsible owner for each prioritized threat.
* [Design independent layers of protection](design-independent-layers-of-protection.md) - Identify independent enforcement points and verify which protections remain if one layer fails.
* [Map application entry and exit points](map-application-entry-and-exit-points.md) - Compare deployed endpoints, jobs and integrations with the data flow map.
* [Model data flows across trust boundaries](model-data-flows-across-trust-boundaries.md) - Identify external actors, processes, stores and flows.
* [Model misuse alongside feature requirements](model-misuse-alongside-feature-requirements.md) - During design review document the actor, unwanted outcome and affected feature for each credible misuse case.
* [Prioritize exposed paths to sensitive data](prioritize-exposed-paths-to-sensitive-data.md) - Trace paths from untrusted callers to privileged operations and sensitive stores.
* [Review changes in exposed interfaces](review-changes-in-exposed-interfaces.md) - Compare the exposed interface inventory before and after each release and investigate unexpected additions.
* [Review secure default configurations](review-secure-default-configurations.md) - Inspect the default deployment for unnecessary exposure and require explicit configuration to enable risky capabilities.
* [Separate conflicting duties](separate-conflicting-duties.md) - Compare role combinations with the required independence of request and approval.
* [Trace misuse cases to verification](trace-misuse-cases-to-verification.md) - Link each accepted case to its control and a test demonstrating the unwanted outcome is prevented.
* [Verify threat mitigations against the implementation](verify-threat-mitigations-against-the-implementation.md) - Map each control to implementation evidence and a test that checks the intended protection.
