---
type: SecurityPractice
title: "Enforce HTTPS with HSTS"
description: "Inspect HTTPS responses for Strict-Transport-Security with an appropriate lifetime."
tags: [web, configuration, tls, nginx]
generated: { by: "codex/gpt-6", at: "2026-12-26T18:49:59Z" }
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/HTTP_Headers_Cheat_Sheet.md"
    title: "OWASP — HTTP Security Response Headers Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/HTTP_Strict_Transport_Security_Cheat_Sheet.md"
    title: "OWASP — HTTP Strict Transport Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Transport_Layer_Security_Cheat_Sheet.md"
    x-redirects:
      - "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Transport_Layer_Protection_Cheat_Sheet.md"
    title: "OWASP — Transport Layer Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/User_Privacy_Protection_Cheat_Sheet.md"
    title: "OWASP — User Privacy Protection Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - id: nginx-hardening
    resource: "https://gixy.getpagespeed.com/nginx-hardening-guide/#3-enable-http-strict-transport-security-hsts"
    title: "Gixy — Complete NGINX Hardening Guide"
---

# Enforce HTTPS with HSTS

## When it applies

An initial insecure navigation can expose a session.

## What to check

Inspect HTTPS responses for Strict-Transport-Security with an appropriate lifetime.
Verify subsequent HTTP navigation upgrades automatically.

When rolling out HSTS, start with a short lifetime during testing. For an
NGINX HTTPS listener, verify that the header reaches error responses where
required through the [effective header directives](../nginx/preserve-security-header-inheritance.md).[^nginx-hardening]

[^nginx-hardening]: Strict transport security.
