---
type: SecurityPractice
title: "Review preload commitments before submission"
description: "Verify long-term HTTPS support across the domain and document removal implications before opting into preload."
tags: [tls, web]
generated: { by: "codex/gpt-6", at: "2026-12-26T18:49:59Z" }
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/HTTP_Strict_Transport_Security_Cheat_Sheet.md"
    title: "OWASP — HTTP Strict Transport Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - id: nginx-hardening
    resource: "https://gixy.getpagespeed.com/nginx-hardening-guide/#3-enable-http-strict-transport-security-hsts"
    title: "Gixy — Complete NGINX Hardening Guide"
---

# Review preload commitments before submission

## When it applies

Preloaded transport policy can persist after server settings change.

## What to check

Verify long-term HTTPS support across the domain and document removal implications
before opting into preload.

Review the deployed header as well as the submission. Add the `preload`
token only when the team is ready to submit the domain.[^nginx-hardening]

[^nginx-hardening]: Strict transport security.
