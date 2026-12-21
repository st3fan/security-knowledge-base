---
type: SecurityPractice
title: "Use own properties for security decisions"
description: "Require explicit ownership checks before reading security-relevant keys on untrusted objects."
tags: [javascript, typescript, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/JavaScript_and_TypeScript_Security_Cheat_Sheet.md"
    title: "OWASP — JavaScript and TypeScript Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Use own properties for security decisions

## When it applies

Inherited fields can unexpectedly supply default permissions.

## What to check

Require explicit ownership checks before reading security-relevant keys on untrusted
objects.
