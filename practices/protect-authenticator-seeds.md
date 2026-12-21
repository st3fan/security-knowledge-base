---
type: SecurityPractice
title: "Protect authenticator seeds"
description: "Verify seed storage is encrypted and excluded from routine logs and user-facing responses."
tags: [authentication, mfa, secrets]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Multifactor_Authentication_Cheat_Sheet.md"
    title: "OWASP — Multifactor Authentication Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Protect authenticator seeds

## When it applies

A copied seed can generate future valid codes.

## What to check

Verify seed storage is encrypted and excluded from routine logs and user-facing
responses.
