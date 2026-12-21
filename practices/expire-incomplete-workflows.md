---
type: SecurityPractice
title: "Expire incomplete workflows"
description: "Resume a stale transaction and verify expired prerequisites must be satisfied again."
tags: [business-logic]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Business_Logic_Security_Cheat_Sheet.md"
    title: "OWASP — Business Logic Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Expire incomplete workflows

## When it applies

Partial approvals can survive changes in context.

## What to check

Resume a stale transaction and verify expired prerequisites must be satisfied again.
