---
type: SecurityPractice
title: "Enforce authorization independently of CORS"
description: "Request protected data without an Origin header and verify server-side permissions still apply."
tags: [cors, web, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/CORS_Security_Cheat_Sheet.md"
    title: "OWASP — CORS Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Enforce authorization independently of CORS

## When it applies

Browser sharing restrictions do not govern non-browser clients.

## What to check

Request protected data without an Origin header and verify server-side permissions
still apply.
