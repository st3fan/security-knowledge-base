---
type: SecurityPractice
title: "Constrain token verification algorithms"
description: "Configure allowed algorithms and key types independently of the token."
tags: [jwt, authentication, cryptography]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/JSON_Web_Token_Cheat_Sheet.md"
    title: "OWASP — JSON Web Token Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/REST_Security_Cheat_Sheet.md"
    title: "OWASP — REST Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Constrain token verification algorithms

## When it applies

Untrusted headers can influence verifier selection.

## What to check

Configure allowed algorithms and key types independently of the token. Reject
unsigned tokens and mismatched key types.
