---
type: SecurityPractice
title: "Implement domain-specific bean constraints"
description: "Trace custom annotations to their validators and test invalid combinations at the binding boundary."
tags: [java, input-validation]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Bean_Validation_Cheat_Sheet.md"
    title: "OWASP — Bean Validation Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Implement domain-specific bean constraints

## When it applies

Type checks alone may accept inconsistent business values.

## What to check

Trace custom annotations to their validators and test invalid combinations at the
binding boundary.
