# nginx

* [Apply NGINX request-rate limits to covered routes](limit-client-request-rates.md) - Verify that declared rate zones are enforced with route-appropriate rates and burst settings.
* [Bound NGINX request header size](bound-request-header-size.md) - Verify that request header buffers impose size limits appropriate for the service.
* [Bound NGINX waits for upstream servers](bound-proxy-upstream-timeouts.md) - Verify that reverse proxy connect, send, and read timeouts limit how long stalled upstreams hold resources.
* [Check how NGINX handles unmatched requests](check-unmatched-request-handling.md) - Verify that requests outside the configured routes cannot read unintended files from the server root.
* [Check proxied paths with repeated slashes](check-proxied-paths-with-repeated-slashes.md) - Verify that preserving repeated slashes cannot change which local file a backend includes.
* [Confine proxied paths to the upstream prefix](confine-proxied-paths-to-the-upstream-prefix.md) - Check that prefix replacement and upstream normalization keep requests within the intended route.
* [Confine static directory aliases to their path boundary](confine-static-directory-aliases.md) - Verify that an NGINX alias for a directory matches the intended URL prefix at a segment boundary.
* [Deny unmatched addresses in NGINX allowlists](deny-unmatched-addresses-in-allowlists.md) - Verify that an IP allowlist explicitly denies clients outside the approved ranges.
* [Disable directory listings where they are unnecessary](disable-unneeded-directory-listing.md) - Verify that NGINX serves directory listings only where publication is intentional.
* [Disable unneeded NGINX server-side includes](disable-unneeded-server-side-includes.md) - Verify that server-side includes are enabled only on routes that require them.
* [Hide the NGINX version in responses](hide-server-version.md) - Verify that externally visible headers and built-in error pages omit the server version.
* [Keep NGINX error logging active](keep-error-logging-active.md) - Verify that effective error log settings record failures to a destination collected by operations.
* [Keep private upstream headers out of responses](keep-private-upstream-headers-out-of-responses.md) - Check that a malformed backend response cannot expose headers hidden by the proxy.
* [Keep relevant response statuses in filtered access logs](retain-relevant-statuses-in-access-logs.md) - Verify that NGINX access-log conditions keep the failure statuses needed for monitoring.
* [Limit concurrent client connections in NGINX](limit-client-connection-concurrency.md) - Verify that the configured connection zone and limit bound simultaneous client activity.
* [Omit unnecessary modules from custom NGINX builds](omit-unused-build-modules.md) - Verify that build options include only modules needed by the deployed service.
* [Preserve NGINX security headers across locations](preserve-security-header-inheritance.md) - Verify that nested header directives preserve required headers on the responses they cover.
* [Reject requests for unrecognized virtual hosts](reject-unrecognized-virtual-hosts.md) - Verify that unknown hostnames reach an explicitly configured rejecting default server.
* [Restrict access to NGINX configuration files](protect-configuration-files.md) - Verify that configuration files and included directories can be changed only by the deployment's trusted principals.
* [Run static security checks on the effective NGINX configuration](analyze-effective-configuration.md) - Verify that a local configuration scan covers included files and reports findings in the deployment workflow.
* [Use trusted DNS resolvers for dynamic upstreams](use-trusted-upstream-dns-resolvers.md) - Verify that NGINX resolves dynamic upstream hostnames through an approved DNS resolver on a trusted network.
* [Verify PHP script targets before FastCGI dispatch](verify-php-script-targets-before-fastcgi.md) - Check that a PHP suffix alone cannot send a nonexistent script path to the interpreter.
