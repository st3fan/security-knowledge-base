---
type: SecurityPractice
title: "Provide legacy frame protection"
description: "Check sensitive responses for a compatible `X-Frame-Options` header such as `DENY` or `SAMEORIGIN` where appropriate."
tags: [web, nginx]
generated: { by: "codex/gpt-6", at: "2026-12-26T18:49:59Z" }
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Clickjacking_Defense_Cheat_Sheet.md"
    title: "OWASP — Clickjacking Defense Cheat Sheet"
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

# Provide legacy frame protection

## When it applies

Older supported browsers may ignore ancestor policy.

## What to check

Check sensitive responses for a compatible `X-Frame-Options` header such as `DENY`
or `SAMEORIGIN` where appropriate.

If NGINX sets the header, check that relevant locations retain it under the
[effective header inheritance rules](../nginx/preserve-security-header-inheritance.md).[^nginx-hardening]

[^nginx-hardening]: Security response headers.
