---
type: SecurityPractice
title: "Review business logic across entry points"
description: "Map the business invariant to every writer and test a negative case for each alternate route."
tags: [code-review, business-logic]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Secure_Code_Review_Cheat_Sheet.md"
    title: "OWASP — Secure Code Review Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Review business logic across entry points

## When it applies

A local check may be bypassed through a different path to the same state.

## What to check

Map the business invariant to every writer and test a negative case for each
alternate route.
