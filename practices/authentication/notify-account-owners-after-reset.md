---
type: SecurityPractice
title: "Notify account owners after reset"
description: "Verify a change notice reaches the owner without including the new password."
tags: [authentication, email]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Forgot_Password_Cheat_Sheet.md"
    title: "OWASP — Forgot Password Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Notify account owners after reset

## When it applies

An unauthorized reset may otherwise pass unnoticed.

## What to check

Verify a change notice reaches the owner without including the new password.
