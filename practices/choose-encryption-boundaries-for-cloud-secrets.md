---
type: SecurityPractice
title: "Choose encryption boundaries for cloud secrets"
description: "Where provider access is outside the trust model, verify encryption happens before upload under separately controlled keys."
tags: [cloud, secrets, cryptography]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Cloud_Secrets_Management_Cheat_Sheet.md"
    title: "OWASP — Cloud Secrets Management Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Choose encryption boundaries for cloud secrets

## When it applies

Service-side encryption leaves plaintext accessible to the decrypting service.

## What to check

Where provider access is outside the trust model, verify encryption happens before
upload under separately controlled keys.
