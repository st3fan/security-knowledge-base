# oidc

* [Bound issued cloud credential lifetime](bound-issued-cloud-credential-lifetime.md) - Compare issued credential expiry with job duration and choose the shortest supported lifetime meeting operational needs.
* [Correlate cloud role use with build runs](correlate-cloud-role-use-with-build-runs.md) - Match provider exchange and access logs to a specific workflow run and check alerts for unexpected principals.
* [Limit identity token issuance to deployment jobs](limit-identity-token-issuance-to-deployment-jobs.md) - Review job-level identity token permission and verify ordinary build jobs cannot request deployment tokens.
* [Retire static keys after federation migration](retire-static-keys-after-federation-migration.md) - After verifying federated access, revoke replaced credentials at the provider and remove copies from pipeline storage.
* [Validate federated issuer and audience](validate-federated-issuer-and-audience.md) - Check the provider trust rule matches the exact issuer and intended token audience alongside workload restrictions.
* [Verify negative cases for workload federation](verify-negative-cases-for-workload-federation.md) - Test that an unintended branch, repository or environment cannot obtain production credentials.
