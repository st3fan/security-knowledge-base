---
type: SecurityPractice
title: "Upgrade password work factors on login"
description: "Verify successful authentication triggers rehashing when stored parameters fall below the current policy."
tags: [authentication, cryptography]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Password_Storage_Cheat_Sheet.md"
    title: "OWASP — Password Storage Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Upgrade password work factors on login

## When it applies

Legacy hashes can persist after stronger defaults are deployed.

## What to check

Verify successful authentication triggers rehashing when stored parameters fall
below the current policy.
