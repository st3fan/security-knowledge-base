# authentication

* [Authenticate external callers at ingress](authenticate-external-callers-at-ingress.md) - Check that every external route passes the shared authentication layer before a trusted internal identity is issued.
* [Authenticate service calls with workload identities](authenticate-service-calls-with-workload-identities.md) - Check mutual TLS verifies a distinct workload identity at both ends of each protected service connection.
* [Avoid account enumeration in authentication](avoid-account-enumeration-in-authentication.md) - Compare response text, status and timing for unknown accounts and incorrect credentials across login and recovery.
* [Avoid counting two knowledge checks as MFA](avoid-counting-two-knowledge-checks-as-mfa.md) - Map each required proof to its factor category and confirm the combination uses independent factors.
* [Block compromised passwords](block-compromised-passwords.md) - Check proposed passwords against a compromised-password list at enrollment and password change.
* [Centralize user credential handling](centralize-user-credential-handling.md) - For new services check that authentication delegates to a shared identity provider instead of maintaining local password copies.
* [Combine login signals across networks](combine-login-signals-across-networks.md) - Correlate account, connection and device patterns before escalating a login challenge.
* [Construct recovery links from trusted origins](construct-recovery-links-from-trusted-origins.md) - Build HTTPS reset links from trusted configuration and test that unexpected host values cannot alter the destination.
* [Consume one-time codes once](consume-one-time-codes-once.md) - Test concurrent verification attempts and require at most one success before expiry.
* [Hash passwords with a dedicated password function](hash-passwords-with-a-dedicated-password-function.md) - Inspect new password records for a salted adaptive hash.
* [Issue single-use password reset tokens](issue-single-use-password-reset-tokens.md) - Check tokens are unpredictable, account-bound and short-lived.
* [Key federated accounts by issuer and subject](key-federated-accounts-by-issuer-and-subject.md) - Inspect identity lookup keys for both verified issuer and subject.
* [Limit one-time code guesses](limit-one-time-code-guesses.md) - Check attempt limits and expiry remain effective when a user requests replacement codes.
* [Limit time-based code tolerance](limit-time-based-code-tolerance.md) - Check the accepted time steps against documented drift requirements and test expired codes.
* [Measure automated login defenses](measure-automated-login-defenses.md) - Track suspicious successes, challenges and legitimate failures together when tuning controls.
* [Monitor authentication failures](monitor-authentication-failures.md) - Verify failed logins and lockouts produce reviewable events and suspicious patterns reach monitoring.
* [Notify account owners after reset](notify-account-owners-after-reset.md) - Verify a change notice reaches the owner without including the new password.
* [Preserve the entire password](preserve-the-entire-password.md) - Test two accepted passwords that differ only near the maximum length.
* [Protect authenticator seeds](protect-authenticator-seeds.md) - Verify seed storage is encrypted and excluded from routine logs and user-facing responses.
* [Protect legacy recovery answers](protect-legacy-recovery-answers.md) - Until retirement, verify answers receive password-like storage protection and cannot be displayed to support staff.
* [Protect lost-factor recovery](protect-lost-factor-recovery.md) - Exercise recovery without a device and verify single-use recovery credentials or strong identity checks are required.
* [Rate limit recovery messages](rate-limit-recovery-messages.md) - Check per-account request limits without locking an account merely because someone requested a reset.
* [Require a second authentication factor](require-a-second-authentication-factor.md) - Verify protected accounts cannot complete login through an alternate route with only a password.
* [Require existing proof for factor replacement](require-existing-proof-for-factor-replacement.md) - Test that changing factors requires independent proof and triggers a notification to the owner.
* [Require fresh proof before sensitive changes](require-fresh-proof-before-sensitive-changes.md) - Test that changing a recovery address or password requires renewed authentication before saving.
* [Require ordinary login after password reset](require-ordinary-login-after-password-reset.md) - Test that reset completion creates no authenticated session and usual factor checks still run.
* [Respect legacy bcrypt input limits](respect-legacy-bcrypt-input-limits.md) - Check legacy bcrypt paths enforce the implementation’s 72-byte limit without silent truncation.
* [Restrict token forwarding to intended recipients](restrict-token-forwarding-to-intended-recipients.md) - Verify the receiving service is an intended audience.
* [Retire security questions](retire-security-questions.md) - Remove knowledge questions from authentication and recovery.
* [Revoke access through unlinked identities](revoke-access-through-unlinked-identities.md) - After unlinking, attempt sign-in with the removed identity and verify it cannot reach the original account.
* [Revoke residual access after compromise recovery](revoke-residual-access-after-compromise-recovery.md) - After verified compromise recovery try previous sessions and unused reset links.
* [Separate internal accounts from public login](separate-internal-accounts-from-public-login.md) - Verify service and administrative backend accounts cannot authenticate through customer-facing routes.
* [Store optional peppers separately](store-optional-peppers-separately.md) - Where a pepper is used, inspect secret storage and recovery plans for separation from the credential database.
* [Support password manager autofill](support-password-manager-autofill.md) - Verify standard form controls allow password manager filling and pasting credentials into sign-in fields.
* [Throttle repeated login failures](throttle-repeated-login-failures.md) - Check account-level failure counters and recovery behavior.
* [Upgrade password work factors on login](upgrade-password-work-factors-on-login.md) - Verify successful authentication triggers rehashing when stored parameters fall below the current policy.
* [Use a distinct salt per password](use-a-distinct-salt-per-password.md) - Verify the password library generates a fresh random salt for each stored credential.
* [Use a supported password hashing fallback](use-a-supported-password-hashing-fallback.md) - When Argon2id is unavailable check scrypt parameters provide at least N of 2^17, r of 8 and p of 1 for the baseline profile.
* [Use safe password comparison functions](use-safe-password-comparison-functions.md) - Trace password verification to the password library’s safe verification routine.
* [Verify both identities before account linking](verify-both-identities-before-account-linking.md) - Require an authenticated session for the existing account and validate fresh proof for the identity being added.
