---
type: SecurityPractice
title: "Map encryption boundaries through intermediaries"
description: "Trace decryption points between endpoints."
tags: [code-review, cryptography]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Secure_Application_Development_Cheat_Sheet.md"
    title: "OWASP — Secure Application Development Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Web_Service_Security_Cheat_Sheet.md"
    title: "OWASP — Web Service Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Map encryption boundaries through intermediaries

## When it applies

Transport protection may terminate before data reaches its intended recipient.

## What to check

Trace decryption points between endpoints. Where intermediaries must not read data,
verify application-level protection survives each hop.
