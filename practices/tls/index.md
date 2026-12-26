# tls

* [Automate certificate renewal](automate-certificate-renewal.md) - Check renewal schedules, deployment to all listeners and alerts for approaching expiration.
* [Check subdomain readiness before extending HSTS](check-subdomain-readiness-before-extending-hsts.md) - Inventory delegated and legacy hosts and confirm each supports valid HTTPS before enabling subdomain coverage.
* [Cover all served hostnames with valid certificates](cover-all-served-hostnames-with-valid-certificates.md) - Compare every public hostname with certificate subject alternative names and verify hostname checks remain enabled.
* [Disable obsolete transport protocols](disable-obsolete-transport-protocols.md) - Prefer TLS 1.3 and limit compatibility to securely configured TLS 1.2 where needed.
* [Disable TLS compression](disable-tls-compression.md) - Inspect server configuration and confirm transport compression cannot be negotiated.
* [Keep replayable operations out of early data](keep-replayable-operations-out-of-early-data.md) - Disable early data for state-changing operations and verify repeated early requests cannot cause duplicate effects.
* [Plan backup pins before key rotation](plan-backup-pins-before-key-rotation.md) - Where pinning is justified, review public key pins and preposition a backup.
* [Require an operational case for pinning](require-an-operational-case-for-pinning.md) - Use pinning only for controlled native clients and servers with a secure update path and known future keys.
* [Restrict access to TLS private key files](restrict-private-key-file-access.md) - Verify that only authorized principals can read or replace private keys used by the TLS listener.
* [Restrict certificate issuance with DNS policy](restrict-certificate-issuance-with-dns-policy.md) - Where appropriate inspect CAA records and verify intended issuers and wildcard policy before renewal.
* [Restrict negotiated cipher suites](restrict-negotiated-cipher-suites.md) - Use a maintained secure configuration favoring authenticated encryption.
* [Review preload commitments before submission](review-preload-commitments-before-submission.md) - Verify long-term HTTPS support across the domain and document removal implications before opting into preload.
* [Use HTTPS across the entire site](use-https-across-the-entire-site.md) - Check redirects and all embedded resources, scripts and form targets for consistent HTTPS use.
