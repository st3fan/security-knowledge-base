---
type: SecurityPractice
title: "Normalize Unicode before validation"
description: "Apply a consistent normalization policy before character checks and test equivalent forms."
tags: [input-validation]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Input_Validation_Cheat_Sheet.md"
    title: "OWASP — Input Validation Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Normalize Unicode before validation

## When it applies

Equivalent spellings can receive different policy decisions.

## What to check

Apply a consistent normalization policy before character checks and test equivalent
forms.
