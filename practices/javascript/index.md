# javascript

* [Avoid dynamic script evaluation](avoid-dynamic-script-evaluation.md) - Search for dynamic function constructors and evaluation calls.
* [Avoid implicit DOM globals](avoid-implicit-dom-globals.md) - Use declared local bindings and check code does not read security settings through implicit document or window names.
* [Construct dynamic views with DOM APIs](construct-dynamic-views-with-dom-apis.md) - Create nodes explicitly and assign only safe properties with fixed names.
* [Disable legacy prototype accessors where feasible](disable-legacy-prototype-accessors-where-feasible.md) - Check compatible server runtimes disable the legacy prototype accessor while retaining separate key validation.
* [Handle asynchronous failures explicitly](handle-asynchronous-failures-explicitly.md) - Verify promise chains and asynchronous handlers propagate failures to a controlled error path.
* [Isolate user-controlled element names](isolate-user-controlled-element-names.md) - Configure HTML sanitization to remove or namespace conflicting name and ID values.
* [Minimize data shared with third-party scripts](minimize-data-shared-with-third-party-scripts.md) - Inspect the data layer for unnecessary personal fields and prefer an explicit limited data feed.
* [Protect shared prototypes from mutation](protect-shared-prototypes-from-mutation.md) - Where compatible freeze shared prototypes during initialization and exercise dependent libraries.
* [Review changes to vendor scripts](review-changes-to-vendor-scripts.md) - Check the approval process covers changes delivered indirectly through tag management systems.
* [Use callable browser callbacks](use-callable-browser-callbacks.md) - Inspect timers and event registration for function references instead of generated code.
* [Use own properties for security decisions](use-own-properties-for-security-decisions.md) - Require explicit ownership checks before reading security-relevant keys on untrusted objects.
* [Use prototype-free dictionaries](use-prototype-free-dictionaries.md) - Use a Map or an object with a null prototype for untrusted dictionary keys.
* [Validate DOM-derived types](validate-dom-derived-types.md) - Check type and allowed values before DOM properties influence script sources or navigation.
* [Validate runtime types at trust boundaries](validate-runtime-types-at-trust-boundaries.md) - Parse external values against a runtime schema before narrowing their types.
* [Verify integrity of externally hosted scripts](verify-integrity-of-externally-hosted-scripts.md) - For fixed external assets verify subresource integrity metadata matches the approved version and changed bytes fail to load.
