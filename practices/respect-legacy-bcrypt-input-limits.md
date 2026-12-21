---
type: SecurityPractice
title: "Respect legacy bcrypt input limits"
description: "Check legacy bcrypt paths enforce the implementation’s 72-byte limit without silent truncation."
tags: [authentication, cryptography]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Password_Storage_Cheat_Sheet.md"
    title: "OWASP — Password Storage Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Respect legacy bcrypt input limits

## When it applies

Multibyte passwords can exceed a byte limit before the character limit.

## What to check

Check legacy bcrypt paths enforce the implementation’s 72-byte limit without silent
truncation.
