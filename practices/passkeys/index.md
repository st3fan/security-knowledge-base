# passkeys

* [Bind passkey challenges to one ceremony](bind-passkey-challenges-to-one-ceremony.md) - Verify unpredictable challenges are short-lived, single-use and bound to the expected ceremony and account context.
* [Minimize authenticator attestation](minimize-authenticator-attestation.md) - Request identifying attestation only when the relying party actually needs verified device properties.
* [Narrow the relying party scope](narrow-the-relying-party-scope.md) - Verify the selected domain covers only intended origins and check complete origins against the configured allowlist.
* [Require authorized passkey enrollment](require-authorized-passkey-enrollment.md) - Bind registration options to an authorized account context and require fresh proof for credential additions.
* [Treat authenticator counters as risk signals](treat-authenticator-counters-as-risk-signals.md) - Review handling of non-increasing counters against authenticator capabilities.
* [Validate passkey responses on the server](validate-passkey-responses-on-the-server.md) - Trace response handling through a maintained verifier checking challenge, origin, relying party, signature and required flags.
