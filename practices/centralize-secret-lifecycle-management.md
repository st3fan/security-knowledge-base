---
type: SecurityPractice
title: "Centralize secret lifecycle management"
description: "Trace each credential to a managed inventory with owner, consumers, expiry and revocation procedure."
tags: [secrets]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Secrets_Management_Cheat_Sheet.md"
    title: "OWASP — Secrets Management Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Centralize secret lifecycle management

## When it applies

Scattered credentials can escape rotation or revocation.

## What to check

Trace each credential to a managed inventory with owner, consumers, expiry and
revocation procedure.
