---
type: SecurityPractice
title: "Use consistent HTTP versions across proxies"
description: "Prefer HTTP/2 across the complete path and identify every remaining downgrade."
tags: [web, networking]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/HTTP_Request_Smuggling_Prevention_Cheat_Sheet.md"
    title: "OWASP — HTTP Request Smuggling Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Use consistent HTTP versions across proxies

## When it applies

Protocol translation can introduce conflicting message boundaries.

## What to check

Prefer HTTP/2 across the complete path and identify every remaining downgrade.
