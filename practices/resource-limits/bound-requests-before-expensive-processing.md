---
type: SecurityPractice
title: "Bound requests before expensive processing"
description: "Inspect limits at ingress and parser boundaries."
tags: [resource-limits, input-validation, nodejs, nginx]
generated: { by: "codex/gpt-6", at: "2026-12-26T18:49:59Z" }
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Denial_of_Service_Cheat_Sheet.md"
    title: "OWASP — Denial of Service Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Nodejs_Security_Cheat_Sheet.md"
    title: "OWASP — NodeJS Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Web_Service_Security_Cheat_Sheet.md"
    title: "OWASP — Web Service Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - id: nginx-hardening
    resource: "https://gixy.getpagespeed.com/nginx-hardening-guide/#9-rate-limiting-and-ddos-protection"
    title: "Gixy — Complete NGINX Hardening Guide"
---

# Bound requests before expensive processing

## When it applies

Large inputs may consume memory before normal validation.

## What to check

Inspect limits at ingress and parser boundaries. Test rejection before allocation
grows with submitted size.

For NGINX, review the effective `client_max_body_size` for the relevant
locations. Verify an oversized synthetic body is rejected at ingress before it
reaches the upstream application.[^nginx-hardening]

[^nginx-hardening]: Traffic and request-size limits.
