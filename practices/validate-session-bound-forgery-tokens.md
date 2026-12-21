---
type: SecurityPractice
title: "Validate session-bound forgery tokens"
description: "For stateful forms verify the server rejects missing, invalid and other-session tokens before mutation."
tags: [web, csrf, sessions, nodejs]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.md"
    title: "OWASP — Cross-Site Request Forgery Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Nodejs_Security_Cheat_Sheet.md"
    title: "OWASP — NodeJS Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Validate session-bound forgery tokens

## When it applies

A browser can attach credentials to an unwanted request.

## What to check

For stateful forms verify the server rejects missing, invalid and other-session
tokens before mutation.
