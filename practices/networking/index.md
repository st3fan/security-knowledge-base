# networking

* [Document allowed interservice flows](document-allowed-interservice-flows.md) - Match source, destination, protocol and port to a documented service dependency and owner.
* [Limit management network paths](limit-management-network-paths.md) - Check each management tool reaches only the endpoints required for its role.
* [Limit wildcard DNS coverage](limit-wildcard-dns-coverage.md) - Review matching subdomains and replace broad records with explicit entries where practical.
* [Remove DNS aliases before releasing resources](remove-dns-aliases-before-releasing-resources.md) - Check teardown automation removes dependent DNS records before releasing the hosting binding.
* [Separate public and internal service tiers](separate-public-and-internal-service-tiers.md) - Check routing between frontend, application and storage zones.
* [Track DNS ownership against live resources](track-dns-ownership-against-live-resources.md) - Reconcile DNS records with active resources and responsible teams.
* [Verify custom domain ownership](verify-custom-domain-ownership.md) - Require the provider’s ownership verification before activating a custom hostname.
