---
type: SecurityPractice
title: "Audit key lifecycle operations"
description: "Check generation, export, rotation and destruction records include actor and key identifier without key material."
tags: [cryptography, secrets, logging]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Key_Management_Cheat_Sheet.md"
    title: "OWASP — Key Management Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Audit key lifecycle operations

## When it applies

Unattributed key changes obscure misuse.

## What to check

Check generation, export, rotation and destruction records include actor and key
identifier without key material.
