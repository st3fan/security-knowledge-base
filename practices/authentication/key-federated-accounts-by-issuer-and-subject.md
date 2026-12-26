---
type: SecurityPractice
title: "Key federated accounts by issuer and subject"
description: "Inspect identity lookup keys for both verified issuer and subject."
tags: [authentication, oidc]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Authentication_Cheat_Sheet.md"
    title: "OWASP — Authentication Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Key federated accounts by issuer and subject

## When it applies

Different providers may assign the same subject identifier.

## What to check

Inspect identity lookup keys for both verified issuer and subject. Test identical
subjects from different issuers.
