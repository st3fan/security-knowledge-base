---
type: SecurityPractice
title: "Make check and update atomic"
description: "Protect the condition and mutation in one transaction or conditional write."
tags: [business-logic, concurrency]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Business_Logic_Security_Cheat_Sheet.md"
    title: "OWASP — Business Logic Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Make check and update atomic

## When it applies

Concurrent requests can both consume the same entitlement.

## What to check

Protect the condition and mutation in one transaction or conditional write. Test
simultaneous attempts against one remaining unit.
