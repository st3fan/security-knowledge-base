---
type: SecurityPractice
title: "Test temporary protections before enforcement"
description: "Evaluate representative valid and invalid requests in a controlled environment and monitor false positives."
tags: [vulnerability-management, security-testing]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Virtual_Patching_Cheat_Sheet.md"
    title: "OWASP — Virtual Patching Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Test temporary protections before enforcement

## When it applies

A compensating rule may reject normal traffic or miss an alternate path.

## What to check

Evaluate representative valid and invalid requests in a controlled environment and
monitor false positives.
