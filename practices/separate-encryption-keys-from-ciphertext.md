---
type: SecurityPractice
title: "Separate encryption keys from ciphertext"
description: "Compare access paths for encrypted records and keys."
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

# Separate encryption keys from ciphertext

## When it applies

A storage compromise can expose both data and its decryption key.

## What to check

Compare access paths for encrypted records and keys. Verify a database-only reader
cannot obtain the key.
