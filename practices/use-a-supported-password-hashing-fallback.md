---
type: SecurityPractice
title: "Use a supported password hashing fallback"
description: "When Argon2id is unavailable check scrypt parameters provide at least N of 2^17, r of 8 and p of 1 for the baseline profile."
tags: [authentication, cryptography]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Password_Storage_Cheat_Sheet.md"
    title: "OWASP — Password Storage Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Use a supported password hashing fallback

## When it applies

Some environments cannot deploy the preferred memory-hard algorithm.

## What to check

When Argon2id is unavailable check scrypt parameters provide at least N of 2^17, r
of 8 and p of 1 for the baseline profile.
