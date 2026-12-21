---
type: SecurityPractice
title: "Verify extracted bearer tokens"
description: "Trace each extracted token to signature, issuer, audience and expiry checks before constructing the principal."
tags: [fastapi, python, api, jwt]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/FastAPI_Security_Cheat_Sheet.md"
    title: "OWASP — FastAPI Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/JSON_Web_Token_Cheat_Sheet.md"
    title: "OWASP — JSON Web Token Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Verify extracted bearer tokens

## When it applies

The authentication helper can return token text without validating it.

## What to check

Trace each extracted token to signature, issuer, audience and expiry checks before
constructing the principal.
