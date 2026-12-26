---
type: SecurityPractice
title: "Rate limit recovery messages"
description: "Check per-account request limits without locking an account merely because someone requested a reset."
tags: [authentication, resource-limits]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Forgot_Password_Cheat_Sheet.md"
    title: "OWASP — Forgot Password Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Rate limit recovery messages

## When it applies

Repeated reset requests can flood a mailbox.

## What to check

Check per-account request limits without locking an account merely because someone
requested a reset.
