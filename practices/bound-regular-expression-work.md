---
type: SecurityPractice
title: "Bound regular expression work"
description: "Limit length before matching and measure near-miss handling for the accepted maximum."
tags: [input-validation, resource-limits]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Input_Validation_Cheat_Sheet.md"
    title: "OWASP — Input Validation Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/JavaScript_and_TypeScript_Security_Cheat_Sheet.md"
    title: "OWASP — JavaScript and TypeScript Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Bound regular expression work

## When it applies

Complex matching can consume excessive CPU on long input.

## What to check

Limit length before matching and measure near-miss handling for the accepted
maximum.
