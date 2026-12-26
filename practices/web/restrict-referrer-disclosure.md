---
type: SecurityPractice
title: "Restrict referrer disclosure"
description: "Inspect Referrer-Policy and test that cross-origin navigation omits sensitive path and query details."
tags: [web, configuration, privacy, nginx]
generated: { by: "codex/gpt-6", at: "2026-12-26T18:49:59Z" }
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/HTTP_Headers_Cheat_Sheet.md"
    title: "OWASP — HTTP Security Response Headers Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - id: nginx-hardening
    resource: "https://gixy.getpagespeed.com/nginx-hardening-guide/#4-add-security-headers"
    title: "Gixy — Complete NGINX Hardening Guide"
---

# Restrict referrer disclosure

## When it applies

Full request URLs can expose private paths to other origins.

## What to check

Inspect Referrer-Policy and test that cross-origin navigation omits sensitive path
and query details.

For a site that allows its origin to be shared across HTTPS origins, check
that a policy such as `strict-origin-when-cross-origin` is explicitly present
in the response.[^nginx-hardening]

[^nginx-hardening]: Security response headers.
