# oauth

* [Avoid implicit token delivery](avoid-implicit-token-delivery.md) - Inspect registered flows and use authorization code exchange with PKCE instead of returning access tokens in redirects.
* [Bind authorization codes with PKCE](bind-authorization-codes-with-pkce.md) - Generate a fresh verifier per transaction and require the matching S256 challenge during redemption.
* [Bind authorization responses to the initiating session](bind-authorization-responses-to-the-initiating-session.md) - Verify transaction-specific CSRF protection using supported PKCE, an appropriate nonce or validated state.
* [Protect refresh tokens against replay](protect-refresh-tokens-against-replay.md) - Verify sender binding or rotation with reuse detection.
* [Restrict token audience and scope](restrict-token-audience-and-scope.md) - Compare requested scopes and intended resource server with actual operations and verify each recipient checks both.
* [Retire password grants](retire-password-grants.md) - Inspect supported grant types and reject direct resource-owner password exchange.
* [Show device authorization intent clearly](show-device-authorization-intent-clearly.md) - Check the verification screen identifies the device flow and displays the code for comparison before confirmation.
* [Verify authorization server identity](verify-authorization-server-identity.md) - Check issuer binding for each callback before choosing a token endpoint.
