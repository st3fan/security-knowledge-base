# web

* [Align cache classification with origin routing](align-cache-classification-with-origin-routing.md) - Test that intermediary rules never cache private dynamic responses based on path suffix alone.
* [Authorize internal forwards](authorize-internal-forwards.md) - Verify the authenticated caller may access the final handler before forwarding.
* [Authorize trusted scripts with nonces or hashes](authorize-trusted-scripts-with-nonces-or-hashes.md) - Inspect enforced script policy.
* [Bind double-submit tokens cryptographically](bind-double-submit-tokens-cryptographically.md) - For stateless defenses verify the token authenticator covers session-specific data and fresh randomness.
* [Check both ends of browser messages](check-both-ends-of-browser-messages.md) - Set a specific target origin and verify incoming origin and sender before consuming data.
* [Check request origins for state changes](check-request-origins-for-state-changes.md) - Compare the complete source origin with the trusted target origin.
* [Close connections after framing errors](close-connections-after-framing-errors.md) - Test malformed requests cause connection closure and never return a contaminated connection to the pool.
* [Constrain form destinations](constrain-form-destinations.md) - Check `form-action` explicitly restricts submissions to approved destinations.
* [Control remote frontend loading](control-remote-frontend-loading.md) - Restrict module locations and verify the deployed artifact corresponds to an approved release.
* [Disable unnecessary embedded objects](disable-unnecessary-embedded-objects.md) - Verify `object-src` denies plugin content where it is unused.
* [Encode untrusted HTML text](encode-untrusted-html-text.md) - Check text insertion uses HTML escaping by default and verify special characters render literally.
* [Encode URL components before HTML embedding](encode-url-components-before-html-embedding.md) - Encode each query component then apply attribute encoding to the constructed URL.
* [Enforce HTTPS with HSTS](enforce-https-with-hsts.md) - Inspect HTTPS responses for Strict-Transport-Security with an appropriate lifetime.
* [Enforce the tested content policy](enforce-the-tested-content-policy.md) - Inspect actual response headers and verify prohibited resources fail to load after rollout.
* [Include response variants in cache keys](include-response-variants-in-cache-keys.md) - Compare inputs affecting the response with key construction and Vary handling.
* [Isolate frontends with unequal trust](isolate-frontends-with-unequal-trust.md) - Use separate origins and sandboxed frames when features require distinct trust boundaries.
* [Isolate newly opened tabs](isolate-newly-opened-tabs.md) - Verify untrusted destinations open without an accessible opener reference.
* [Keep forgery tokens out of URLs](keep-forgery-tokens-out-of-urls.md) - Inspect generated links and request logs.
* [Keep session identifiers out of local storage](keep-session-identifiers-out-of-local-storage.md) - Inspect browser storage after authentication.
* [Keep untrusted data out of executable contexts](keep-untrusted-data-out-of-executable-contexts.md) - Trace template substitutions into script bodies and event handlers.
* [Map redirect choices to trusted destinations](map-redirect-choices-to-trusted-destinations.md) - Prefer server-side destination identifiers.
* [Prevent browser MIME sniffing](prevent-browser-mime-sniffing.md) - Set the correct content type and `X-Content-Type-Options: nosniff` on applicable responses.
* [Prevent retention of sensitive responses](prevent-retention-of-sensitive-responses.md) - Check confidential responses use `Cache-Control: no-store` through the final proxy.
* [Protect mutations from safe method requests](protect-mutations-from-safe-method-requests.md) - Verify read-only methods such as GET do not alter application state.
* [Provide legacy frame protection](provide-legacy-frame-protection.md) - Check sensitive responses for a compatible `X-Frame-Options` header such as `DENY` or `SAMEORIGIN` where appropriate.
* [Quote and encode HTML attribute values](quote-and-encode-html-attribute-values.md) - Keep attribute names fixed and safe.
* [Reject ambiguous HTTP message framing](reject-ambiguous-http-message-framing.md) - Verify all HTTP/1.1 hops reject conflicting length or transfer framing rather than forwarding ambiguous input.
* [Restrict cross-origin resource embedding](restrict-cross-origin-resource-embedding.md) - Set an appropriate Cross-Origin-Resource-Policy on sensitive resources and verify unintended embedding is blocked.
* [Restrict framing with ancestor policy](restrict-framing-with-ancestor-policy.md) - Send an enforced CSP `frame-ancestors` directive on HTML responses.
* [Restrict referrer disclosure](restrict-referrer-disclosure.md) - Inspect Referrer-Policy and test that cross-origin navigation omits sensitive path and query details.
* [Restrict unused browser features with Permissions Policy](restrict-unused-browser-features.md) - Verify that the response policy disables browser capabilities the application does not need.
* [Sandbox untrusted embedded content](sandbox-untrusted-embedded-content.md) - Inspect iframe sandbox tokens and grant only capabilities needed by the embedded content.
* [Sanitize intentionally accepted HTML](sanitize-intentionally-accepted-html.md) - Use a maintained HTML sanitizer with a restrictive policy.
* [Separate sensitive browsing contexts](separate-sensitive-browsing-contexts.md) - Check Cross-Origin-Opener-Policy isolates sensitive pages while intended authentication flows still work.
* [Set an explicit SameSite cookie policy](set-an-explicit-samesite-cookie-policy.md) - Use the strictest compatible SameSite mode and verify independent forgery checks still guard sensitive requests.
* [Test cache behavior across the complete request path](test-cache-behavior-across-the-complete-request-path.md) - Warm the deployed cache as one user and request the same resource as another.
* [Use consistent HTTP versions across proxies](use-consistent-http-versions-across-proxies.md) - Prefer HTTP/2 across the complete path and identify every remaining downgrade.
* [Use fetch metadata to constrain cross-site requests](use-fetch-metadata-to-constrain-cross-site-requests.md) - Check request site and destination against intended navigation or embedding patterns.
* [Use framework request forgery protection](use-framework-request-forgery-protection.md) - Check framework protection covers all cookie-authenticated state changes and review every exemption.
* [Use structured serializers for browser data](use-structured-serializers-for-browser-data.md) - Check payloads use a maintained serializer and verify round trips preserve delimiter-containing fields.
* [Use text-only DOM sinks](use-text-only-dom-sinks.md) - Check plain text updates use `textContent` or equivalent text nodes rather than HTML parsing.
* [Validate downgraded HTTP requests](validate-downgraded-http-requests.md) - Check the proxy validates pseudo-headers, field characters and body length before serializing HTTP/1.1.
* [Validate link schemes before rendering](validate-link-schemes-before-rendering.md) - Parse external destinations and allow only required safe schemes before attribute encoding.
* [Validate session-bound forgery tokens](validate-session-bound-forgery-tokens.md) - For stateful forms verify the server rejects missing, invalid and other-session tokens before mutation.
