---
type: SecurityPractice
title: "Bind authorization to one transaction"
description: "Verify the server issues transaction-specific proof and invalidates it when significant data changes."
tags: [authorization, business-logic]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Transaction_Authorization_Cheat_Sheet.md"
    title: "OWASP — Transaction Authorization Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Bind authorization to one transaction

## When it applies

A reusable approval can authorize changed or repeated operations.

## What to check

Verify the server issues transaction-specific proof and invalidates it when
significant data changes.
