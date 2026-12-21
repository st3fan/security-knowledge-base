---
type: SecurityPractice
title: "Vary cached responses by origin"
description: "For dynamic origin responses verify `Vary: Origin` and test cache hits from two distinct origins."
tags: [cors, web]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/CORS_Security_Cheat_Sheet.md"
    title: "OWASP — CORS Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Web_Cache_Security_Cheat_Sheet.md"
    title: "OWASP — Web Cache Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Vary cached responses by origin

## When it applies

A shared cache may reuse the wrong origin policy.

## What to check

For dynamic origin responses verify `Vary: Origin` and test cache hits from two
distinct origins.
