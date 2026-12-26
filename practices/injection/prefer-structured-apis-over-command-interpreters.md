---
type: SecurityPractice
title: "Prefer structured APIs over command interpreters"
description: "Trace externally influenced values to interpreter calls."
tags: [injection]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Injection_Prevention_Cheat_Sheet.md"
    title: "OWASP — Injection Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/OS_Command_Injection_Defense_Cheat_Sheet.md"
    title: "OWASP — OS Command Injection Defense Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Prefer structured APIs over command interpreters

## When it applies

Constructing executable strings mixes syntax with input.

## What to check

Trace externally influenced values to interpreter calls. Use a structured library
operation where one exists.
