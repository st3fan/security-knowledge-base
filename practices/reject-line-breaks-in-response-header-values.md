---
type: SecurityPractice
title: "Reject line breaks in response header values"
description: "Use header APIs that reject carriage returns and line feeds."
tags: [input-validation, web]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Input_Validation_Cheat_Sheet.md"
    title: "OWASP — Input Validation Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Reject line breaks in response header values

## When it applies

Control characters can alter response structure.

## What to check

Use header APIs that reject carriage returns and line feeds. Test values after
decoding.
