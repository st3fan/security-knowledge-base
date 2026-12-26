---
type: SecurityPractice
title: "Prevent browser MIME sniffing"
description: "Set the correct content type and `X-Content-Type-Options: nosniff` on applicable responses."
tags: [web, configuration, nginx]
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

# Prevent browser MIME sniffing

## When it applies

Content can be interpreted as a more dangerous type.

## What to check

Set the correct content type and `X-Content-Type-Options: nosniff` on applicable
responses.

Where NGINX sets `X-Content-Type-Options`, inspect representative responses
from locations that set their own headers as well as those that inherit them.[^nginx-hardening]

[^nginx-hardening]: Security response headers.
