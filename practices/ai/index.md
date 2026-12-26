# ai

* [Authenticate outcome events before use](authenticate-outcome-events-before-use.md) - Verify the event authenticator against the received payload before any field changes settlement or model state.
* [Bind approval to the proposed tool action](bind-approval-to-the-proposed-tool-action.md) - Compare the executing identity, tool, target and arguments with the approved request.
* [Check consent for synthetic likenesses](check-consent-for-synthetic-likenesses.md) - Require authorization for the proposed voice or likeness before generation begins.
* [Check generated edits against the requested scope](check-generated-edits-against-the-requested-scope.md) - Compare every modified file with the accepted task and investigate unexpected authorization or configuration changes.
* [Clear model job artifacts at teardown](clear-model-job-artifacts-at-teardown.md) - Inspect the worker after normal completion and cancellation for checkpoints, prompt logs and temporary artifacts.
* [Constrain generated markup](constrain-generated-markup.md) - Restrict links and embedded resources in the renderer.
* [Delay training on disputed outcomes](delay-training-on-disputed-outcomes.md) - Check the training cutoff against the fraud review window.
* [Gate ad targeting on consent](gate-ad-targeting-on-consent.md) - Trace consent and purpose checks to feature retrieval.
* [Inspect hidden retrieved content](inspect-hidden-retrieved-content.md) - Compare model input with visible document text and exclude hidden or unauthorized content before inference.
* [Isolate persistent agent memory](isolate-persistent-agent-memory.md) - Check ownership on memory writes and retrieval.
* [Isolate shared model execution](isolate-shared-model-execution.md) - Verify runtime and accelerator allocation separate workloads with different trust levels.
* [Keep conversation roles under server control](keep-conversation-roles-under-server-control.md) - Reconstruct conversation history from trusted state and reject client-supplied role escalation.
* [Limit agent execution budgets](limit-agent-execution-budgets.md) - Test that tool calls stop at the configured cost, time or iteration limit.
* [Limit retrieved context size](limit-retrieved-context-size.md) - Check per-document and total retrieval budgets before constructing the model request.
* [Limit tools to the delegated task](limit-tools-to-the-delegated-task.md) - Inspect the tool allowlist and scopes per task.
* [Minimize coding assistant context](minimize-coding-assistant-context.md) - Inspect included files and tool results before submission.
* [Monitor anomalous model behavior](monitor-anomalous-model-behavior.md) - Check inference monitoring captures anomalous usage and output trends without retaining sensitive prompts.
* [Partition answer caches by access scope](partition-answer-caches-by-access-scope.md) - Check cache keys reflect tenant and permission scope and invalidate entries when rights change.
* [Partition model caches by tenant](partition-model-caches-by-tenant.md) - Check that cache keys and retrieval namespaces include authenticated tenant identity.
* [Prepare model rollback](prepare-model-rollback.md) - Test that operators can withdraw an affected version and restore a known trusted artifact.
* [Preserve access controls on retrieved chunks](preserve-access-controls-on-retrieved-chunks.md) - Propagate document permissions to every chunk and enforce them for the current caller before context assembly.
* [Propagate deletions through retrieval stores](propagate-deletions-through-retrieval-stores.md) - Delete a test document and verify related chunks, embeddings and cached answers cease to be retrievable.
* [Record agent tool decisions](record-agent-tool-decisions.md) - Trace a tool call from the initiating principal through authorization to its outcome using correlated events.
* [Record training data lineage](record-training-data-lineage.md) - Verify each model release identifies approved data versions and preprocessing steps.
* [Restrict inference API consumption](restrict-inference-api-consumption.md) - Check authentication and per-caller usage budgets before scheduling expensive model work.
* [Review persistent assistant instructions](review-persistent-assistant-instructions.md) - Inspect instruction and configuration diffs for new permissions or directives unrelated to the requested task.
* [Review third-party agent skills](review-third-party-agent-skills.md) - Inspect skill instructions, scripts and requested permissions before activation.
* [Separate retrieved instructions from agent policy](separate-retrieved-instructions-from-agent-policy.md) - Treat retrieved text as data.
* [Stage changes to deployed models](stage-changes-to-deployed-models.md) - Evaluate the candidate on shadow traffic or a limited rollout before expanding exposure.
* [Test injection defenses by observable effects](test-injection-defenses-by-observable-effects.md) - Assert protected data stays private and prohibited actions never execute in direct and indirect input tests.
* [Trace answers to authorized evidence](trace-answers-to-authorized-evidence.md) - Validate citations against retrieved document identifiers and the caller’s current access.
* [Validate agent outputs before execution](validate-agent-outputs-before-execution.md) - Match output to the tool schema and reject unknown operations or out-of-range values before dispatch.
* [Verify document provenance before indexing](verify-document-provenance-before-indexing.md) - Check ingestion authenticates the source and verifies integrity before accepting updated documents.
* [Verify generated tests independently](verify-generated-tests-independently.md) - Inspect test diffs for weakened coverage and execute the relevant tests independently of the assistant’s report.
* [Verify model artifacts before loading](verify-model-artifacts-before-loading.md) - Verify the artifact signature against a trusted signer before activation.
