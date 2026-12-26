---
type: SecurityPractice
title: "Protect shared prototypes from mutation"
description: "Where compatible freeze shared prototypes during initialization and exercise dependent libraries."
tags: [javascript, input-validation]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Prototype_Pollution_Prevention_Cheat_Sheet.md"
    title: "OWASP — Prototype Pollution Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Protect shared prototypes from mutation

## When it applies

Unexpected changes to built-in objects affect unrelated code.

## What to check

Where compatible freeze shared prototypes during initialization and exercise
dependent libraries.
