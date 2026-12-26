# multi-tenancy

* [Budget shared resources per tenant](budget-shared-resources-per-tenant.md) - Test quotas with two active tenants and confirm heavy usage by one leaves capacity for the other.
* [Derive tenant scope from verified identity](derive-tenant-scope-from-verified-identity.md) - Resolve tenant membership from authenticated context and reject any conflicting tenant selection.
* [Enforce row policies with restricted database roles](enforce-row-policies-with-restricted-database-roles.md) - Inspect runtime database roles and test isolation using the application’s actual connection identity.
* [Partition application caches by tenant](partition-application-caches-by-tenant.md) - Include verified tenant identity in cache keys and test reads after another tenant warms the cache.
* [Revalidate tenant context in background work](revalidate-tenant-context-in-background-work.md) - Trace tenant scope from enqueue through worker lookup and verify the worker rejects invalid context.
* [Scope stored files to tenants](scope-stored-files-to-tenants.md) - Check storage paths and authorization on download against the verified tenant.
* [Scope tenant settings to database transactions](scope-tenant-settings-to-database-transactions.md) - Set tenant context within the transaction and verify cleanup after both commit and rollback.
