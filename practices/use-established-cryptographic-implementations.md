---
type: SecurityPractice
title: "Use established cryptographic implementations"
description: "Check encryption and key generation delegate to maintained cryptographic libraries using approved algorithms."
tags: [cryptography, data-storage]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Cryptographic_Storage_Cheat_Sheet.md"
    title: "OWASP — Cryptographic Storage Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Use established cryptographic implementations

## When it applies

Custom primitives can invalidate a storage design.

## What to check

Check encryption and key generation delegate to maintained cryptographic libraries
using approved algorithms.
