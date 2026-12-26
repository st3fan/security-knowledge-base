# agents

* [Anchor evidence checks in independent policy](anchor-evidence-checks-in-independent-policy.md) - Load expected signer and artifact requirements from trusted reviewer configuration and reject mismatches with the submitted evidence.
* [Authenticate delegated agent requests](authenticate-delegated-agent-requests.md) - Verify the sending agent’s identity and delegated scope before honoring a request from another agent.
* [Bind execution evidence to an artifact and run](bind-execution-evidence-to-an-artifact-and-run.md) - Compare the recorded artifact digest and execution identifier with the expected job and inputs.
* [Block payments when screening fails](block-payments-when-screening-fails.md) - Simulate an unavailable screening service and confirm settlement remains blocked without an affirmative result.
* [Detect incomplete execution records](detect-incomplete-execution-records.md) - Reconcile recorded steps with an independent expected sequence and treat unexplained gaps as incomplete evidence.
* [Distinguish event time from receipt time](distinguish-event-time-from-receipt-time.md) - Identify the clock and trust source for each timestamp and limit conclusions to the ordering actually supported.
* [Handle evidence delivery failures explicitly](handle-evidence-delivery-failures-explicitly.md) - Test interrupted recording and delivery.
* [Identify who can alter execution evidence](identify-who-can-alter-execution-evidence.md) - Map write and modification permissions for each record and check for independent corroboration.
* [Preserve payment delegation history](preserve-payment-delegation-history.md) - Trace each handoff to its initiating and receiving identities and the corresponding receipt.
* [Record screening list freshness](record-screening-list-freshness.md) - Check the signed receipt identifies the list version or timestamp and that stale evidence fails the freshness policy.
* [Screen payment counterparties](screen-payment-counterparties.md) - Check each relevant party against the applicable lists before releasing funds.
* [Screen the operator behind an agent](screen-the-operator-behind-an-agent.md) - Trace the agent to its controlling entity and verify a screening decision exists for that operator.
* [Separate evidence verification from issuance](separate-evidence-verification-from-issuance.md) - Verify reviewers can authenticate records without obtaining authority to create valid ones.
* [Sign canonical screening receipts](sign-canonical-screening-receipts.md) - Verify both signing and verification use the same canonical JSON serialization and cover the decision fields.
* [Verify payment agent identity before screening](verify-payment-agent-identity-before-screening.md) - Check the agent’s verified credentials before accepting its screening request.
