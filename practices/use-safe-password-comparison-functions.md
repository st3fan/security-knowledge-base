---
type: SecurityPractice
title: "Use safe password comparison functions"
description: "Trace password verification to the password library’s safe verification routine."
tags: [authentication, cryptography]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Authentication_Cheat_Sheet.md"
    title: "OWASP — Authentication Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Use safe password comparison functions

## When it applies

Handwritten comparisons can leak information about matching prefixes.

## What to check

Trace password verification to the password library’s safe verification routine.
