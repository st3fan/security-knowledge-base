---
type: SecurityPractice
title: "Test lower roles against privileged actions"
description: "Replay each administrative operation as an ordinary user and confirm the server rejects it."
tags: [authorization, security-testing]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Authorization_Regression_Testing_Cheat_Sheet.md"
    title: "OWASP — Authorization Regression Testing Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Test lower roles against privileged actions

## When it applies

Interface restrictions may hide missing server checks.

## What to check

Replay each administrative operation as an ordinary user and confirm the server
rejects it.
