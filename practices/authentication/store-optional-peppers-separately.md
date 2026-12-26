---
type: SecurityPractice
title: "Store optional peppers separately"
description: "Where a pepper is used, inspect secret storage and recovery plans for separation from the credential database."
tags: [authentication, cryptography, secrets]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Password_Storage_Cheat_Sheet.md"
    title: "OWASP — Password Storage Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Store optional peppers separately

## When it applies

A pepper stored with the hashes provides little additional protection.

## What to check

Where a pepper is used, inspect secret storage and recovery plans for separation
from the credential database.
