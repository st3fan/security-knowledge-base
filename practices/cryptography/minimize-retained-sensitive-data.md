---
type: SecurityPractice
title: "Minimize retained sensitive data"
description: "Map each sensitive field to a retention need and verify unnecessary copies are removed."
tags: [cryptography, data-storage, privacy]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Cryptographic_Storage_Cheat_Sheet.md"
    title: "OWASP — Cryptographic Storage Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Secure_Application_Development_Cheat_Sheet.md"
    title: "OWASP — Secure Application Development Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Minimize retained sensitive data

## When it applies

Stored personal data remains exposed even when encrypted.

## What to check

Map each sensitive field to a retention need and verify unnecessary copies are
removed.
