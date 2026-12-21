---
type: SecurityPractice
title: "Revoke vehicle access after handover"
description: "Test that ownership transfer invalidates the previous principal’s command privileges."
tags: [automotive, embedded, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Automotive_Security_Cheat_Sheet.md"
    title: "OWASP — Automotive Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Revoke vehicle access after handover

## When it applies

Former owners can retain remote control.

## What to check

Test that ownership transfer invalidates the previous principal’s command
privileges.
