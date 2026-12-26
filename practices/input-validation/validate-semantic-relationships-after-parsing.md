---
type: SecurityPractice
title: "Validate semantic relationships after parsing"
description: "Test inconsistent values such as an end date before its start after type checks succeed."
tags: [input-validation, business-logic]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Input_Validation_Cheat_Sheet.md"
    title: "OWASP — Input Validation Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Validate semantic relationships after parsing

## When it applies

Well-formed fields can violate business constraints together.

## What to check

Test inconsistent values such as an end date before its start after type checks
succeed.
