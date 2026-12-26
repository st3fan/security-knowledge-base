---
type: SecurityPractice
title: "Protect changes to approval methods"
description: "Require authorization with the current method before replacing it and enforce the selected method on the server."
tags: [authorization, business-logic, mfa]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Transaction_Authorization_Cheat_Sheet.md"
    title: "OWASP — Transaction Authorization Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Protect changes to approval methods

## When it applies

A compromised session may switch to a weaker factor.

## What to check

Require authorization with the current method before replacing it and enforce the
selected method on the server.
