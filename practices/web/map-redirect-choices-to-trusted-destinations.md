---
type: SecurityPractice
title: "Map redirect choices to trusted destinations"
description: "Prefer server-side destination identifiers."
tags: [web, input-validation, nginx]
generated: { by: "codex/gpt-6", at: "2026-12-26T19:07:18Z" }
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Unvalidated_Redirects_and_Forwards_Cheat_Sheet.md"
    title: "OWASP — Unvalidated Redirects and Forwards Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - id: nginx-guide
    resource: "https://wisdom.gitbook.io/gyan/nginx/security-hardening-in-nginx#id-2.-ssl-tls-setup-and-http-to-https-redirection"
    title: "Security Hardening in NGINX — HTTP to HTTPS redirection"
  - id: nginx-host-docs
    resource: "https://nginx.org/en/docs/http/ngx_http_core_module.html#var_host"
    title: "NGINX documentation — Host variable"
---

# Map redirect choices to trusted destinations

## When it applies

An arbitrary destination can use a trusted application as a misleading redirect.

## What to check

Prefer server-side destination identifiers. Where URLs are necessary parse and
allowlist exact supported destinations.

For an NGINX HTTP-to-HTTPS redirect, verify that the hostname in `Location`
comes from a fixed configured name or a mapping of approved hostnames. If the
rule uses `$host`, verify that [virtual-host selection](../nginx/reject-unrecognized-virtual-hosts.md)
limits the redirect to approved request hostnames. In staging, confirm an
approved hostname redirects to its HTTPS destination and an unconfigured
hostname cannot become the redirect destination.[^nginx-guide][^nginx-host-docs]

[^nginx-guide]: Example of a redirect built from the request hostname.
[^nginx-host-docs]: Sources and fallback order for the host variable.
