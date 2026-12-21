---
type: SecurityPractice
title: "Generate security values with secure randomness"
description: "Trace key and token generation to a cryptographically secure platform random source."
tags: [cryptography, data-storage, secrets]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Cryptographic_Storage_Cheat_Sheet.md"
    title: "OWASP — Cryptographic Storage Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Key_Management_Cheat_Sheet.md"
    title: "OWASP — Key Management Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Generate security values with secure randomness

## When it applies

Predictable general-purpose generators can compromise secrets.

## What to check

Trace key and token generation to a cryptographically secure platform random source.
