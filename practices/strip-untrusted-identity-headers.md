---
type: SecurityPractice
title: "Strip untrusted identity headers"
description: "Check the proxy removes externally supplied identity fields and sets them only from verified claims."
tags: [microservices, authentication]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Identity_Propagation_Patterns_Cheat_Sheet.md"
    title: "OWASP — Identity Propagation Patterns Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Strip untrusted identity headers

## When it applies

Client headers can impersonate a trusted internal assertion.

## What to check

Check the proxy removes externally supplied identity fields and sets them only from
verified claims.
