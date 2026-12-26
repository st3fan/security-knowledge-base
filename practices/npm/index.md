# npm

* [Enforce deterministic package installation](enforce-deterministic-package-installation.md) - Check a committed lockfile and verify clean CI installation fails when manifests disagree.
* [Inspect package contents before publication](inspect-package-contents-before-publication.md) - Review a dry-run package file listing and allowlist intended distribution files.
* [Limit dependency lifecycle scripts](limit-dependency-lifecycle-scripts.md) - Disable install scripts by default where practical and review explicit exceptions before enabling them.
* [Prefer federated package publishing](prefer-federated-package-publishing.md) - Bind the registry’s trusted publisher to the approved workflow and remove obsolete static publish credentials.
* [Require strong registry account authentication](require-strong-registry-account-authentication.md) - Verify publishing accounts enforce multifactor authentication for sensitive operations.
* [Route private packages to trusted registries](route-private-packages-to-trusted-registries.md) - Map internal namespaces to the intended registry and test missing private packages do not fall back to public resolution.
* [Verify package identity before installation](verify-package-identity-before-installation.md) - Compare names, maintainers and repository links with trusted documentation before approving a dependency.
