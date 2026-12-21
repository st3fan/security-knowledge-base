---
type: SecurityPractice
title: "Check approval immediately before execution"
description: "Exercise each execution path with missing or stale approval and verify the final server-side gate stops the operation."
tags: [authorization, business-logic]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Transaction_Authorization_Cheat_Sheet.md"
    title: "OWASP — Transaction Authorization Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Check approval immediately before execution

## When it applies

An alternate route can bypass earlier confirmation.

## What to check

Exercise each execution path with missing or stale approval and verify the final
server-side gate stops the operation.
