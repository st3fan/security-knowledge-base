---
type: SecurityPractice
title: "Consume only the verified assertion"
description: "Trace the verified element reference to the exact assertion consumed by authentication logic."
tags: [saml, authentication, cryptography]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/SAML_Security_Cheat_Sheet.md"
    title: "OWASP — SAML Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Consume only the verified assertion

## When it applies

A valid signature may cover a different element from the one used for login.

## What to check

Trace the verified element reference to the exact assertion consumed by
authentication logic.
