# kubernetes

* [Constrain cluster role bindings](constrain-cluster-role-bindings.md) - Inspect effective verbs, namespaces and resource names for each service account.
* [Encrypt cluster secrets at rest](encrypt-cluster-secrets-at-rest.md) - Inspect encryption configuration and verify stored records were rewritten under the active provider.
* [Enforce workload security at admission](enforce-workload-security-at-admission.md) - Verify namespace admission rules reject a noncompliant pod instead of merely logging a warning.
* [Isolate workload traffic with network policies](isolate-workload-traffic-with-network-policies.md) - Review default-deny coverage and explicit flows.
* [Monitor workload behavior against peer replicas](monitor-workload-behavior-against-peer-replicas.md) - Compare activity across replicas of the same deployment and verify deviations reach monitoring.
* [Restrict cluster state store access](restrict-cluster-state-store-access.md) - Check network restrictions and authenticated connections limit datastore access to approved control plane clients.
* [Restrict node management endpoints](restrict-node-management-endpoints.md) - Verify node agents require authenticated authorized access and are reachable only from intended management networks.
* [Restrict workloads to authorized images](restrict-workloads-to-authorized-images.md) - Check admission policy verifies image provenance and rejects artifacts from unauthorized sources.
* [Set cluster resource quotas](set-cluster-resource-quotas.md) - Check namespace quotas and container limits against runtime consumption.
