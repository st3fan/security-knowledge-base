---
type: SecurityPractice
title: "Prevent redirect bypass of destination checks"
description: "Disable automatic redirects or repeat destination checks on each permitted hop."
tags: [ssrf, networking]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.md"
    title: "OWASP — Server-Side Request Forgery Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Webhook_Security_Cheat_Sheet.md"
    title: "OWASP — Webhook Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Prevent redirect bypass of destination checks

## When it applies

An allowed address can redirect a server-side client elsewhere.

## What to check

Disable automatic redirects or repeat destination checks on each permitted hop.
