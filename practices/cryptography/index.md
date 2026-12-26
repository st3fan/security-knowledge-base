# cryptography

* [Audit key lifecycle operations](audit-key-lifecycle-operations.md) - Check generation, export, rotation and destruction records include actor and key identifier without key material.
* [Dedicate keys to a single purpose](dedicate-keys-to-a-single-purpose.md) - Compare key identifiers across signing, encryption and wrapping operations.
* [Define key rotation periods](define-key-rotation-periods.md) - Inspect key creation dates and cryptoperiods.
* [Generate security values with secure randomness](generate-security-values-with-secure-randomness.md) - Trace key and token generation to a cryptographically secure platform random source.
* [Inventory cryptographic dependencies](inventory-cryptographic-dependencies.md) - Record affected uses, owners, versions, protected data and supported upgrade paths.
* [Minimize retained sensitive data](minimize-retained-sensitive-data.md) - Map each sensitive field to a retention need and verify unnecessary copies are removed.
* [Prioritize cryptographic migration by exposure](prioritize-cryptographic-migration-by-exposure.md) - Compare protection lifetime and migration lead time when sequencing supported replacements.
* [Protect key distribution](protect-key-distribution.md) - Trace provisioning to an authenticated protected channel or approved key wrapping operation.
* [Separate encryption keys from ciphertext](separate-encryption-keys-from-ciphertext.md) - Compare access paths for encrypted records and keys.
* [Test cryptographic migration end to end](test-cryptographic-migration-end-to-end.md) - Exercise representative clients, proxies and services together before rollout.
* [Test recovery of encrypted data](test-recovery-of-encrypted-data.md) - Restore a protected key backup under controlled access and verify authorized decryption succeeds.
* [Track temporary cryptographic exceptions](track-temporary-cryptographic-exceptions.md) - Assign owners and retirement criteria to remaining legacy configurations and verify removal after migration.
* [Use authenticated encryption for stored records](use-authenticated-encryption-for-stored-records.md) - Check the library uses authenticated encryption and refuses altered records before releasing plaintext.
* [Use established cryptographic implementations](use-established-cryptographic-implementations.md) - Check encryption and key generation delegate to maintained cryptographic libraries using approved algorithms.
* [Use supported migration implementations](use-supported-migration-implementations.md) - Verify migration uses maintained library and protocol support for standardized mechanisms.
