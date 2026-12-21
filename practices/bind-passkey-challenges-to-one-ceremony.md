---
type: SecurityPractice
title: "Bind passkey challenges to one ceremony"
description: "Verify unpredictable challenges are short-lived, single-use and bound to the expected ceremony and account context."
tags: [passkeys, authentication]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Passkey_Security_Cheat_Sheet.md"
    title: "OWASP — Passkey Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Bind passkey challenges to one ceremony

## When it applies

A previously valid response may be replayed or used for another purpose.

## What to check

Verify unpredictable challenges are short-lived, single-use and bound to the
expected ceremony and account context.
