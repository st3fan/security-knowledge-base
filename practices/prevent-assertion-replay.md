---
type: SecurityPractice
title: "Prevent assertion replay"
description: "Validate time restrictions and reject previously consumed assertion identifiers within the acceptance window."
tags: [saml, authentication]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/SAML_Security_Cheat_Sheet.md"
    title: "OWASP — SAML Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Prevent assertion replay

## When it applies

A captured valid response may be submitted again.

## What to check

Validate time restrictions and reject previously consumed assertion identifiers
within the acceptance window.
