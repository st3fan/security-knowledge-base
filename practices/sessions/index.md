# sessions

* [Challenge suspicious session reuse](challenge-suspicious-session-reuse.md) - Verify suspicious sessions require renewed proof before continuing sensitive work.
* [Detect changes in session context](detect-changes-in-session-context.md) - Compare current client and network signals with the session baseline.
* [Enforce absolute session expiry](enforce-absolute-session-expiry.md) - Test active sessions still require renewed authentication after the maximum lifetime.
* [Enforce idle session expiry](enforce-idle-session-expiry.md) - Advance server time past the inactivity limit and verify replay of the old cookie fails.
* [Generate opaque session identifiers](generate-opaque-session-identifiers.md) - Use a secure framework generator with sufficient random entropy and keep identity and privileges server-side.
* [Invalidate sessions on logout](invalidate-sessions-on-logout.md) - Replay the previous identifier after sign-out and verify the server refuses it.
* [Narrow cookie host scope](narrow-cookie-host-scope.md) - Omit the Domain attribute where possible and verify the cookie is sent only to intended hosts.
* [Prevent script access to session cookies](prevent-script-access-to-session-cookies.md) - Check authentication cookies carry HttpOnly and application scripts do not depend on reading them.
* [Protect session cookies in transit](protect-session-cookies-in-transit.md) - Inspect all session cookie issuance and renewal paths for the Secure attribute.
* [Record session lifecycle events safely](record-session-lifecycle-events-safely.md) - Trace creation, renewal and invalidation using a non-reusable correlation value.
* [Regenerate sessions after privilege changes](regenerate-sessions-after-privilege-changes.md) - Test login and elevation issue new identifiers and invalidate previous ones.
* [Reject unissued session identifiers](reject-unissued-session-identifiers.md) - Submit an unknown session ID and verify the server allocates a fresh value instead of adopting it.
