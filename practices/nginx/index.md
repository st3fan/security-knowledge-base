# nginx

* [Check how NGINX handles unmatched requests](check-unmatched-request-handling.md) - Verify that requests outside the configured routes cannot read unintended files from the server root.
* [Check proxied paths with repeated slashes](check-proxied-paths-with-repeated-slashes.md) - Verify that preserving repeated slashes cannot change which local file a backend includes.
* [Confine proxied paths to the upstream prefix](confine-proxied-paths-to-the-upstream-prefix.md) - Check that prefix replacement and upstream normalization keep requests within the intended route.
* [Keep private upstream headers out of responses](keep-private-upstream-headers-out-of-responses.md) - Check that a malformed backend response cannot expose headers hidden by the proxy.
* [Verify PHP script targets before FastCGI dispatch](verify-php-script-targets-before-fastcgi.md) - Check that a PHP suffix alone cannot send a nonexistent script path to the interpreter.
