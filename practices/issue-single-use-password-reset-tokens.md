---
type: SecurityPractice
title: "Issue single-use password reset tokens"
description: "Check tokens are unpredictable, account-bound and short-lived."
tags: [authentication]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Forgot_Password_Cheat_Sheet.md"
    title: "OWASP — Forgot Password Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Issue single-use password reset tokens

## When it applies

An old or replayed link may grant renewed control.

## What to check

Check tokens are unpredictable, account-bound and short-lived. Verify successful use
invalidates the token even under concurrent requests.
