---
type: SecurityPractice
title: "Require ordinary login after password reset"
description: "Test that reset completion creates no authenticated session and usual factor checks still run."
tags: [authentication, sessions]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Forgot_Password_Cheat_Sheet.md"
    title: "OWASP — Forgot Password Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Require ordinary login after password reset

## When it applies

Automatic sign-in may skip protections on the normal login path.

## What to check

Test that reset completion creates no authenticated session and usual factor checks
still run.
