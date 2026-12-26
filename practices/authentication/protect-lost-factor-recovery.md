---
type: SecurityPractice
title: "Protect lost-factor recovery"
description: "Exercise recovery without a device and verify single-use recovery credentials or strong identity checks are required."
tags: [authentication, mfa]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Multifactor_Authentication_Cheat_Sheet.md"
    title: "OWASP — Multifactor Authentication Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Protect lost-factor recovery

## When it applies

A weak reset can bypass every enrolled factor.

## What to check

Exercise recovery without a device and verify single-use recovery credentials or
strong identity checks are required.
