---
type: SecurityPractice
title: "Use configured federation signing keys"
description: "Verify signatures against keys from trusted federation metadata and test planned certificate rollover."
tags: [saml, authentication, cryptography]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/SAML_Security_Cheat_Sheet.md"
    title: "OWASP — SAML Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Use configured federation signing keys

## When it applies

A message can supply an untrusted signing certificate.

## What to check

Verify signatures against keys from trusted federation metadata and test planned
certificate rollover.
