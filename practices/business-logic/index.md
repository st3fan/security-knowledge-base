# business-logic

* [Deduplicate consequential retries](deduplicate-consequential-retries.md) - Submit the same idempotency key twice and verify only one business effect occurs.
* [Enforce legal workflow transitions](enforce-legal-workflow-transitions.md) - Check server-side state before each transition.
* [Expire incomplete workflows](expire-incomplete-workflows.md) - Resume a stale transaction and verify expired prerequisites must be satisfied again.
* [Make check and update atomic](make-check-and-update-atomic.md) - Protect the condition and mutation in one transaction or conditional write.
* [Recalculate order totals on the server](recalculate-order-totals-on-the-server.md) - Recompute totals from trusted prices and approved discounts at checkout.
