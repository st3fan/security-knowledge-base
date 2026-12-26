---
type: SecurityPractice
title: "Test recovery of encrypted data"
description: "Restore a protected key backup under controlled access and verify authorized decryption succeeds."
tags: [cryptography, secrets]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Key_Management_Cheat_Sheet.md"
    title: "OWASP — Key Management Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Test recovery of encrypted data

## When it applies

Loss of decryption keys can make backups useless.

## What to check

Restore a protected key backup under controlled access and verify authorized
decryption succeeds.
