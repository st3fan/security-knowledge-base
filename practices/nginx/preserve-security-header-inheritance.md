---
type: SecurityPractice
title: "Preserve NGINX security headers across locations"
description: "Verify that nested header directives preserve required headers on the responses they cover."
tags: [nginx, configuration, web]
generated: { by: "codex/gpt-6", at: "2026-12-26T18:49:33Z" }
sources:
  - id: nginx-hardening
    resource: "https://gixy.getpagespeed.com/nginx-hardening-guide/#4-add-security-headers"
    title: "Gixy — Complete NGINX Hardening Guide"
  - id: nginx-header-docs
    resource: "https://nginx.org/en/docs/http/ngx_http_headers_module.html#add_header_inherit"
    title: "NGINX documentation — Header inheritance"
---

# Preserve NGINX security headers across locations

## When it applies

Under the default inheritance rules, a child block with its own `add_header`
loses the parent's `add_header` entries. The affected route can then omit a
security header configured at server scope.[^nginx-hardening]

## What to check

Inspect the effective directives for each relevant virtual host and location.
With default inheritance, redeclare required headers in a child that defines its
own headers. NGINX 1.29.3 and later also support `add_header_inherit merge`.
Check the effective inheritance mode and verify the resulting values, including
possible duplicates. Compare a successful response and any redirect or error
response that requires the header. Check for `always` where the status would
otherwise skip the header.[^nginx-hardening][^nginx-header-docs]

[^nginx-hardening]: Security response headers.
[^nginx-header-docs]: Version-specific inheritance modes.
