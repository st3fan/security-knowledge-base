---
type: SecurityPractice
title: "Dedicate keys to a single purpose"
description: "Compare key identifiers across signing, encryption and wrapping operations."
tags: [cryptography, secrets]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Key_Management_Cheat_Sheet.md"
    title: "OWASP — Key Management Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Dedicate keys to a single purpose

## When it applies

Sharing a key across operations complicates compromise recovery.

## What to check

Compare key identifiers across signing, encryption and wrapping operations. Verify
allowed usage matches the assigned purpose.
