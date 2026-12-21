---
type: SecurityPractice
title: "Define key rotation periods"
description: "Inspect key creation dates and cryptoperiods."
tags: [cryptography, secrets]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Key_Management_Cheat_Sheet.md"
    title: "OWASP — Key Management Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Define key rotation periods

## When it applies

Long-lived keys extend the consequences of disclosure.

## What to check

Inspect key creation dates and cryptoperiods. Test replacement and access to data
encrypted under prior versions.
