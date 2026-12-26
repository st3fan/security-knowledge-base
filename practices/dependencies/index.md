# dependencies

* [Bind inventory to the release digest](bind-inventory-to-the-release-digest.md) - Verify signed inventory evidence references the digest of the artifact under review.
* [Generate an SBOM per release](generate-an-sbom-per-release.md) - Compare the released artifact’s components with its build-specific inventory and record gaps.
* [Include transitive relationships in the SBOM](include-transitive-relationships-in-the-sbom.md) - Verify component identifiers, resolved versions and dependency edges against the built package.
* [Prioritize vulnerable components by exposure](prioritize-vulnerable-components-by-exposure.md) - Compare current exploitation evidence with deployed versions, reachable code paths and exposure when ordering fixes.
* [Regression test dependency fixes](regression-test-dependency-fixes.md) - Exercise affected functionality against the patched version before promotion and retain the result.
* [Trace advisories to shipped versions](trace-advisories-to-shipped-versions.md) - Query retained inventories by affected component and version and identify owners of impacted releases.
* [Track mitigations for blocked upgrades](track-mitigations-for-blocked-upgrades.md) - Document the temporary workaround, verify it limits exposure and assign responsibility for upgrading or replacing the dependency.
* [Verify supplier non-impact claims](verify-supplier-non-impact-claims.md) - Match the supplier’s justification to the actual artifact, configuration and usage before suppressing a finding.
