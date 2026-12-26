---
type: SecurityPractice
title: "Use callable browser callbacks"
description: "Inspect timers and event registration for function references instead of generated code."
tags: [javascript, web, xss, injection]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.md"
    title: "OWASP — DOM based XSS Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Use callable browser callbacks

## When it applies

String callbacks invoke the script parser with dynamic text.

## What to check

Inspect timers and event registration for function references instead of generated
code.
