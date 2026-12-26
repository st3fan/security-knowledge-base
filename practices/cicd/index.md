# cicd

* [Isolate build execution environments](isolate-build-execution-environments.md) - Inspect worker allocation and cleanup.
* [Keep deployment secrets out of builds](keep-deployment-secrets-out-of-builds.md) - Check whether the target workload can retrieve its own credentials at runtime.
* [Log build credential access](log-build-credential-access.md) - Match secret access events to job identity and purpose without recording secret values.
* [Require short-lived build credentials](require-short-lived-build-credentials.md) - Trace issuance and expiry for each job credential and verify the lease matches the job’s required access period.
* [Review build integrations](review-build-integrations.md) - Compare each integration’s grants and maintained version with its actual build responsibilities.
* [Review pipeline changes before merge](review-pipeline-changes-before-merge.md) - Verify protected branches require independent review of build scripts and configuration.
* [Verify release artifact integrity](verify-release-artifact-integrity.md) - Check the deployed artifact against trusted build evidence before promotion.
