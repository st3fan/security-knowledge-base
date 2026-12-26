---
type: SecurityPractice
title: "Protect key distribution"
description: "Trace provisioning to an authenticated protected channel or approved key wrapping operation."
tags: [cryptography, secrets]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Key_Management_Cheat_Sheet.md"
    title: "OWASP — Key Management Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Protect key distribution

## When it applies

Transferring raw keys can disclose them outside protected storage.

## What to check

Trace provisioning to an authenticated protected channel or approved key wrapping
operation.
