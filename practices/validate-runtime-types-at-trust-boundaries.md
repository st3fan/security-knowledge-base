---
type: SecurityPractice
title: "Validate runtime types at trust boundaries"
description: "Parse external values against a runtime schema before narrowing their types."
tags: [javascript, typescript, input-validation]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/JavaScript_and_TypeScript_Security_Cheat_Sheet.md"
    title: "OWASP — JavaScript and TypeScript Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Validate runtime types at trust boundaries

## When it applies

Static annotations disappear at runtime.

## What to check

Parse external values against a runtime schema before narrowing their types. Test
deliberately mismatched fields.
