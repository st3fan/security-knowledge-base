# github-actions

* [Allow only approved actions and reusable workflows](allowlist-workflow-dependencies.md) - Limit external workflow dependencies through the effective Actions policy.
* [Authorize comment-triggered workflows](authorize-comment-triggered-workflows.md) - Check the actor’s permission before accepting a command from `issue_comment` or starting privileged work.
* [Automate routine action version updates](update-action-versions.md) - Check that Dependabot tracks the workflow references the project uses.
* [Bind deployment credentials to the protected environment](scope-deployment-credentials.md) - Prevent jobs outside the environment from acquiring the same deployment access.
* [Block compromised actions centrally](block-compromised-actions.md) - Use a policy exclusion to stop affected versions across repositories.
* [Check container image pins inside actions](pin-action-images.md) - Verify the image selected by a pinned action cannot drift.
* [Check nested actions inside composite actions](pin-composite-action-dependencies.md) - Verify that every nested action resolves to reviewed code.
* [Check publisher trust for tag-based action references](review-action-tag-trust.md) - Assess the publisher when an unlocked dependency still uses a tag.
* [Check the original event before privileged workflow_run jobs](verify-workflow-run-origin.md) - Reject upstream pull request runs before performing sensitive follow-up work.
* [Check what one workflow job can change for another](review-job-isolation.md) - Identify shared resources that let a less trusted job influence a privileged job.
* [Choose VM-based hosted runners for jobs requiring VM isolation](choose-vm-isolated-runners.md) - Verify that the selected hosted runner provides the isolation the job needs.
* [Coordinate action vulnerability fixes privately](coordinate-action-fixes.md) - Give maintainers and reporters a private place to prepare the patch.
* [Curate shared automation components](curate-shared-automation-components.md) - Trace common operations to maintained shared definitions and verify consumers receive reviewed updates.
* [Delete workflow logs that expose secrets](delete-exposed-run-logs.md) - Remove the run logs containing a visible credential.
* [Disable administrator bypass of deployment protections](disable-deployment-bypass.md) - Ensure sensitive environment rules apply to administrators.
* [Disable persisted checkout credentials](disable-persisted-checkout-credentials.md) - Keep checkout credentials out of later steps unless authenticated Git operations require them.
* [Enable Dependabot alerts for supported action versions](monitor-action-alerts.md) - Check which action references receive vulnerability notifications.
* [Enable security updates for vulnerable actions](update-vulnerable-actions.md) - Use Dependabot to propose the smallest supported update that fixes a reported vulnerability.
* [Enforce action pinning through policy](enforce-action-pinning.md) - Make immutable action selection an enforced setting across the intended repositories.
* [Evaluate workflow execution rules before enforcement](evaluate-workflow-protections.md) - Use policy insights to identify legitimate runs a proposed rule would block.
* [Extract upstream artifacts outside the checkout](isolate-workflow-artifacts.md) - Keep downloaded files separate from scripts and configuration in the working tree.
* [Grant GITHUB_TOKEN permissions per job](restrict-github-token.md) - Keep the default token limited to reading contents and justify any extra job permissions.
* [Identify downstream users of a vulnerable action](identify-action-consumers.md) - Use the dependents view to plan outreach for a reported issue.
* [Include Actions workflows in CodeQL analysis](scan-workflows-with-codeql.md) - Verify that code scanning actually analyzes workflow YAML.
* [Include the runner image inventory in build records](include-runner-sbom.md) - Preserve the hosted image SBOM alongside the artifact’s build inventory.
* [Inspect workflow changes before approving held runs](review-held-workflow-runs.md) - Review the revision a held run will execute before releasing it.
* [Inventory actions and reusable workflows in the dependency graph](inventory-workflow-dependencies.md) - Identify the owner, caller and selected revision of each workflow dependency.
* [Inventory Actions secrets and their owners](inventory-actions-secrets.md) - Record the purpose, owner and repository access of each stored secret.
* [Keep credentials out of workflow files](keep-secrets-out-of-workflows.md) - Use GitHub secrets for sensitive values referenced in workflow YAML.
* [Keep default branch caches read-only for untrusted triggers](protect-default-branch-cache.md) - Allow only trusted runs to populate caches used by the default branch.
* [Keep release jobs independent of untrusted caches](keep-release-jobs-independent-of-untrusted-caches.md) - Review release and publishing workflows for implicit and explicit cache restores.
* [Keep secrets out of process arguments on shared hosts](avoid-runner-secret-arguments.md) - Prevent other jobs on the runner from reading command-line credentials.
* [Keep self-hosted runner software current](update-self-hosted-runners.md) - Track the runner versions actually deployed across the fleet.
* [Keep untrusted checkouts out of privileged workflows](prevent-untrusted-checkouts.md) - Verify the repository and revision selected by each privileged checkout.
* [Keep untrusted data out of GITHUB_ENV](protect-workflow-environment.md) - Prevent upstream output from defining environment variables for later steps.
* [Keep untrusted pull requests off self-hosted runners](restrict-self-hosted-runner-inputs.md) - Check who can run contributor code on persistent or ephemeral self-hosted machines.
* [Limit network access from self-hosted runners](restrict-runner-network.md) - Check whether jobs can reach sensitive services through the runner network.
* [Limit pull_request_target exceptions to specific files](restrict-pull-request-target-policy.md) - Keep the public repository event block in place except for approved metadata workflows.
* [Limit which events can start sensitive workflows](restrict-workflow-events.md) - Check execution policy against each workflow’s intended triggers.
* [Limit which repositories can register self-hosted runners](control-runner-registration.md) - Use organization policy to control repository-level runner creation.
* [Limit who can start sensitive workflows](restrict-workflow-actors.md) - Use file-specific actor rules to distinguish deployment operators from contributors.
* [Limit workflow credentials to the operations they need](scope-workflow-credentials.md) - Compare each stored credential’s grants with the steps that use it.
* [Limit workflow_run to trusted source branches](filter-workflow-run-branches.md) - Constrain which branches can start a privileged follow-up workflow.
* [Lock workflow dependencies and their source repositories](lock-workflow-dependencies.md) - Prefer a workflow lockfile that fixes direct and transitive actions to known commits.
* [Look up action advisories before accepting a revision](check-action-advisories.md) - Compare the selected release or commit with published vulnerability information.
* [Manage workflow execution rules as code](manage-workflow-execution-rules.md) - Keep actor and event protections consistent across repositories with versioned rules.
* [Mask sensitive values created during a job](mask-runtime-secrets.md) - Register each sensitive representation before any step can log it.
* [Match the full OIDC subject for deployments](scope-oidc-subjects.md) - Restrict deployment credentials to the intended repository and environment.
* [Pass event data to JavaScript actions as inputs](pass-event-data-as-action-inputs.md) - Keep contributor-controlled values out of generated script text.
* [Pass event values through the step environment](isolate-shell-inputs.md) - Keep untrusted expressions out of inline shell source.
* [Pass only named secrets to reusable workflows](pass-only-named-secrets-to-reusable-workflows.md) - Replace broad secret inheritance with explicit mappings and verify the callee needs each value.
* [Pin external reusable workflow calls to full commit SHAs](pin-reusable-workflows.md) - Review job-level uses references independently of action pinning and lockfiles.
* [Pin unlocked actions to full commit IDs](pin-action-commits.md) - Use immutable revisions when a workflow dependency lockfile is unavailable.
* [Prepare a pipeline incident response plan](prepare-a-pipeline-incident-response-plan.md) - Verify responders can identify affected runs, contain execution and revoke exposed credentials.
* [Prevent deployment initiators from approving their own runs](prevent-deployment-self-review.md) - Require an independent reviewer for sensitive deployments.
* [Publish a security advisory when the action fix ships](publish-action-advisories.md) - Tell downstream projects which versions need an update.
* [Quote shell variables used as single arguments](quote-shell-variables.md) - Preserve argument boundaries when workflow inputs contain whitespace.
* [Register runners at the level responsible for managing them](align-runner-ownership.md) - Match runner administration rights to the team that owns the machines.
* [Remove unnecessary credentials from runner hosts](minimize-runner-credentials.md) - Check which host credentials are available to workflow processes.
* [Remove unused workflow secrets](remove-unused-workflow-secrets.md) - Periodically reconcile registered secrets with active consumers.
* [Require approval before releasing sensitive environment secrets](review-environment-secret-access.md) - Use environment reviewers to gate jobs that need protected credentials.
* [Require approval for every external fork contributor](require-fork-workflow-approval.md) - Ensure repeat contributors still need approval for fork pull request workflows.
* [Require code owner review for workflow changes](protect-workflow-changes.md) - Route changes under .github/workflows/ to designated reviewers.
* [Require code scanning results before merge](require-code-scanning-results.md) - Enforce the repository’s scanning criteria in the target branch ruleset.
* [Require human review before merging to the default branch](require-human-merge-review.md) - Protect the default branch with a pull request and human approval rule.
* [Require successful status checks before merge](require-merge-status-checks.md) - Make the project’s automated checks mandatory on protected branches.
* [Require verified commit signatures](require-signed-commits.md) - Enforce signature verification for commits entering protected branches.
* [Reserve privileged workflow triggers for jobs that need them](justify-privileged-triggers.md) - Check why a workflow needs pull_request_target or workflow_run.
* [Reserve repository ruleset bypass for emergencies](limit-ruleset-bypass.md) - Limit which actors can skip review and validation requirements.
* [Restrict AI assistants in build jobs](restrict-ai-assistants-in-build-jobs.md) - Check who may invoke the assistant and ensure untrusted content cannot trigger privileged tool use.
* [Restrict deployment branches and tags](restrict-deployment-refs.md) - Allow only approved release references to target sensitive environments.
* [Restrict OIDC access to approved reusable workflows](restrict-oidc-workflow-identity.md) - Check the workflow path and revision that the identity provider trusts.
* [Restrict outbound connections from GitHub-hosted runners](limit-hosted-runner-egress.md) - Use externally enforced destination rules where hosted runner controls are available.
* [Restrict pull request creation and approval by workflows](restrict-automated-pull-requests.md) - Review the Actions setting that permits automated pull requests and approvals.
* [Review Actions allowlist changes as code](manage-action-allowlists-as-code.md) - Keep a record of requests and approvals for new workflow dependencies.
* [Review GitHub Actions audit events](audit-actions-events.md) - Use account and organization logs to attribute sensitive Actions changes.
* [Review the code of third-party actions and workflows](audit-workflow-dependencies.md) - Inspect the implementation selected by each external workflow reference.
* [Review the software inventory of the hosted runner](review-runner-sbom.md) - Check preinstalled build tools against the SBOM for the actual runner image.
* [Review uses of repository ruleset bypass](audit-ruleset-bypass.md) - Reconcile bypass events with expected emergency changes.
* [Rotate credentials exposed in workflow logs](rotate-exposed-workflow-secrets.md) - Invalidate the leaked credential even if the log has been deleted.
* [Rotate long-lived workflow secrets periodically](rotate-workflow-secrets.md) - Limit how long an undetected credential leak remains useful.
* [Run OpenSSF Scorecard on workflow changes](run-openssf-scorecard.md) - Use automated checks to surface workflow supply chain risks during review.
* [Scan workflow changes for exposed secrets](scan-workflow-changes-for-exposed-secrets.md) - Check secret scanning covers workflow definitions and referenced scripts with actionable alerts.
* [Screen action changes in pull requests](review-action-dependency-changes.md) - Inspect the dependency diff for vulnerabilities introduced by workflow changes.
* [Separate self-hosted runners by repository trust](restrict-runner-groups.md) - Restrict runner group access to the organizations and repositories that need it.
* [Set a restricted default for GITHUB_TOKEN](set-restricted-token-default.md) - Prevent permissive inherited token defaults across repositories.
* [Stage lockfile enforcement across reusable workflow repositories](enforce-workflow-lockfiles.md) - Check readiness of both callers and callees before requiring lockfiles.
* [Start each just-in-time runner in a clean environment](reset-jit-runner-hosts.md) - Check how reused hardware is prepared for the next job.
* [Store each sensitive value separately](separate-workflow-secrets.md) - Give each credential its own secret so the runner can recognize it in output.
* [Test secret redaction on failure paths](test-workflow-redaction.md) - Inspect successful and failed runs for exposed credentials.
* [Tie action commit pins to upstream releases](track-action-release-pins.md) - Keep an auditable mapping from each action SHA to the release it represents.
* [Trace workflow secrets to their destinations](trace-workflow-secrets.md) - Check where repository scripts and actions send or print credentials.
* [Treat upstream workflow artifacts as untrusted input](review-workflow-artifacts.md) - Trace downloaded artifacts across the workflow_run privilege boundary.
* [Use immutable repository identifiers in OIDC subjects](use-immutable-oidc-identifiers.md) - Bind trust to stable owner and repository IDs so a reused name cannot inherit access.
* [Use just-in-time registration for single-job runners](use-jit-runners.md) - Ensure that a self-hosted runner registration accepts at most one job.
* [Use OIDC for workflow access to cloud services](use-workflow-oidc.md) - Obtain short-lived credentials for the job through OpenID Connect.
* [Use the pull request commit ID when selecting a revision](prefer-pull-request-sha.md) - Avoid contributor-controlled branch names in executable contexts.
* [Verify external code downloaded by actions](verify-action-downloads.md) - Require verification before running binaries or scripts fetched at runtime.
* [Verify release immutability on every tag update](verify-immutable-action-releases.md) - Confirm each new tag still has the immutability protection relied on by the workflow.
