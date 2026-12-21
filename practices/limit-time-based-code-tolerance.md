---
type: SecurityPractice
title: "Limit time-based code tolerance"
description: "Check the accepted time steps against documented drift requirements and test expired codes."
tags: [authentication, mfa]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Multifactor_Authentication_Cheat_Sheet.md"
    title: "OWASP — Multifactor Authentication Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Limit time-based code tolerance

## When it applies

Generous clock skew increases the replay window.

## What to check

Check the accepted time steps against documented drift requirements and test expired
codes.
