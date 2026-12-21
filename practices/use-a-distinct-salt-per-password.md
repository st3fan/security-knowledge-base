---
type: SecurityPractice
title: "Use a distinct salt per password"
description: "Verify the password library generates a fresh random salt for each stored credential."
tags: [authentication, cryptography]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Password_Storage_Cheat_Sheet.md"
    title: "OWASP — Password Storage Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Use a distinct salt per password

## When it applies

Equal passwords can yield correlated records.

## What to check

Verify the password library generates a fresh random salt for each stored
credential.
