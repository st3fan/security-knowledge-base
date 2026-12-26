# logging

* [Exclude secrets from logs](exclude-secrets-from-logs.md) - Exercise failure paths and inspect collected logs for passwords, tokens and sensitive payloads.
* [Expire retained log copies](expire-retained-log-copies.md) - Compare deletion schedules across active logs, exports and archived copies.
* [Limit access to log readers](limit-access-to-log-readers.md) - Review read grants on collectors, dashboards and archives and verify access follows the intended support roles.
* [Log access denials with resource context](log-access-denials-with-resource-context.md) - Verify denied operations record the relevant principal and target identifiers without sensitive content.
* [Neutralize log delimiters](neutralize-log-delimiters.md) - Use structured fields and encode line breaks or delimiters.
* [Protect collected logs against modification](protect-collected-logs-against-modification.md) - Separate log writers from readers and administrators.
* [Record security event context](record-security-event-context.md) - Check events include time, actor, action, affected resource, outcome and an interaction identifier.
* [Record token lifecycle events](record-token-lifecycle-events.md) - Correlate token issuance, revocation and detected reuse by safe identifiers without storing bearer values.
* [Test logging outages](test-logging-outages.md) - Simulate write failure and verify safe application behavior and an observable logging fault.
* [Use a consistent security event vocabulary](use-a-consistent-security-event-vocabulary.md) - Check producers use stable identifiers and documented fields for equivalent security events.
