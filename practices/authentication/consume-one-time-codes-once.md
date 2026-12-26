---
type: SecurityPractice
title: "Consume one-time codes once"
description: "Test concurrent verification attempts and require at most one success before expiry."
tags: [authentication, mfa]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Multifactor_Authentication_Cheat_Sheet.md"
    title: "OWASP — Multifactor Authentication Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Transaction_Authorization_Cheat_Sheet.md"
    title: "OWASP — Transaction Authorization Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Consume one-time codes once

## When it applies

A valid code can be submitted repeatedly during its lifetime.

## What to check

Test concurrent verification attempts and require at most one success before expiry.
