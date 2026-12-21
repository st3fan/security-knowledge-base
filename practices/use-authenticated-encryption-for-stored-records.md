---
type: SecurityPractice
title: "Use authenticated encryption for stored records"
description: "Check the library uses authenticated encryption and refuses altered records before releasing plaintext."
tags: [cryptography, data-storage]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Cryptographic_Storage_Cheat_Sheet.md"
    title: "OWASP — Cryptographic Storage Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Use authenticated encryption for stored records

## When it applies

Confidentiality alone may leave modified ciphertext undetected.

## What to check

Check the library uses authenticated encryption and refuses altered records before
releasing plaintext.
