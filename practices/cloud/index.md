# cloud

* [Choose encryption boundaries for cloud secrets](choose-encryption-boundaries-for-cloud-secrets.md) - Where provider access is outside the trust model, verify encryption happens before upload under separately controlled keys.
* [Constrain signed storage URLs](constrain-signed-storage-urls.md) - Verify each link covers only the intended object, operation and short validity period.
* [Keep object storage private by default](keep-object-storage-private-by-default.md) - Check account and bucket policies block public access and isolate deliberately public content.
* [Plan for secret service quotas](plan-for-secret-service-quotas.md) - Compare peak retrieval demand with service quotas and exercise throttled startup behavior.
* [Route private workloads through controlled egress](route-private-workloads-through-controlled-egress.md) - Match subnet routes and egress rules to required external destinations and verify private workloads lack direct public paths.
* [Scope cloud roles per workload](scope-cloud-roles-per-workload.md) - Trace effective role assignments to the exact resources and operations each workload needs.
* [Scope cloud secret retrieval](scope-cloud-secret-retrieval.md) - Inspect identity policies against exact secret resources and operations.
* [Separate production and development accounts](separate-production-and-development-accounts.md) - Inspect account or project separation and review each cross-environment trust grant.
