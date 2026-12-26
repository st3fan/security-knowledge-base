---
type: SecurityPractice
title: "Bind federation responses to requests"
description: "For initiated sign-in verify request correlation, intended recipient, issuer and audience before establishing a session."
tags: [saml, authentication]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/SAML_Security_Cheat_Sheet.md"
    title: "OWASP — SAML Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Bind federation responses to requests

## When it applies

An unrelated response can complete a pending login.

## What to check

For initiated sign-in verify request correlation, intended recipient, issuer and
audience before establishing a session.
