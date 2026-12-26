---
type: SecurityPractice
title: "Enforce the tested content policy"
description: "Inspect actual response headers and verify prohibited resources fail to load after rollout."
tags: [web, csp, nginx]
generated: { by: "codex/gpt-6", at: "2026-12-26T18:49:59Z" }
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Content_Security_Policy_Cheat_Sheet.md"
    title: "OWASP — Content Security Policy Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Django_Security_Cheat_Sheet.md"
    title: "OWASP — Django Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/HTTP_Headers_Cheat_Sheet.md"
    title: "OWASP — HTTP Security Response Headers Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - id: nginx-hardening
    resource: "https://gixy.getpagespeed.com/nginx-hardening-guide/#4-add-security-headers"
    title: "Gixy — Complete NGINX Hardening Guide"
---

# Enforce the tested content policy

## When it applies

Report-only rules provide visibility without blocking execution.

## What to check

Inspect actual response headers and verify prohibited resources fail to load after
rollout.

If NGINX supplies the enforced policy, review the effective
`Content-Security-Policy` header on each relevant response. Check that it
matches the application's own resource requirements.[^nginx-hardening]

[^nginx-hardening]: Security response headers.
