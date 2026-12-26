---
type: SecurityPractice
title: "Validate server-side against allowed values"
description: "Submit a value outside the interface’s selectable set and verify rejection before processing."
tags: [input-validation]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Input_Validation_Cheat_Sheet.md"
    title: "OWASP — Input Validation Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Secure_Application_Development_Cheat_Sheet.md"
    title: "OWASP — Secure Application Development Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Web_Frontend_Security_Cheat_Sheet.md"
    title: "OWASP — Web Frontend Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Validate server-side against allowed values

## When it applies

Client controls can be bypassed or stale.

## What to check

Submit a value outside the interface’s selectable set and verify rejection before
processing.
