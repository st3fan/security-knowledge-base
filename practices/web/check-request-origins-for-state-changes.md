---
type: SecurityPractice
title: "Check request origins for state changes"
description: "Compare the complete source origin with the trusted target origin."
tags: [web, csrf, nginx]
generated: { by: "codex/gpt-6", at: "2026-12-26T19:07:18Z" }
sources:
  - id: csrf-origin-checks
    resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.md"
    title: "OWASP — Cross-Site Request Forgery Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - id: nginx-guide
    resource: "https://wisdom.gitbook.io/gyan/nginx/security-hardening-in-nginx#id-8.-proxying-to-backend-and-handling-subdomains"
    title: "Security Hardening in NGINX — Upstream Origin header example"
---

# Check request origins for state changes

## When it applies

Cross-site submissions may arrive without a preflight.

## What to check

Compare the complete source origin with the trusted target origin. Define handling
for missing origin and referrer evidence.[^csrf-origin-checks]

If the backend checks `Origin`, inspect the effective NGINX `proxy_set_header`
rules. Verify that supplied origins reach the backend as sent and a request
without `Origin` stays distinguishable from one with an approved origin. In
staging, confirm both paths reach the intended validation decision, including
the application's configured fallback for missing origin evidence.[^nginx-guide][^csrf-origin-checks]

[^csrf-origin-checks]: Source-origin verification and fallback for missing headers.
[^nginx-guide]: Example of assigning a fallback `Origin` at the proxy.
