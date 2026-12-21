---
type: SecurityPractice
title: "Budget queries by resolver cost"
description: "Check estimated cost accounts for field expense and list multiplicity before resolution."
tags: [graphql, api, resource-limits]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/GraphQL_Cheat_Sheet.md"
    title: "OWASP — GraphQL Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Budget queries by resolver cost

## When it applies

A shallow query can still invoke expensive operations.

## What to check

Check estimated cost accounts for field expense and list multiplicity before
resolution.
