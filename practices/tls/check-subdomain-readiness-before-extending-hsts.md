---
type: SecurityPractice
title: "Check subdomain readiness before extending HSTS"
description: "Inventory delegated and legacy hosts and confirm each supports valid HTTPS before enabling subdomain coverage."
tags: [tls, web]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/HTTP_Strict_Transport_Security_Cheat_Sheet.md"
    title: "OWASP — HTTP Strict Transport Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - id: nginx-hardening
    resource: "https://gixy.getpagespeed.com/nginx-hardening-guide/#3-enable-http-strict-transport-security-hsts"
    title: "Gixy — Complete NGINX Hardening Guide"
---

# Check subdomain readiness before extending HSTS

## When it applies

Insecure subdomains can become unreachable under inherited HTTPS policy.

## What to check

Inventory delegated and legacy hosts and confirm each supports valid HTTPS before
enabling subdomain coverage.[^nginx-hardening]

[^nginx-hardening]: Strict transport security.
