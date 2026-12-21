---
type: SecurityPractice
title: "Bound query depth and result breadth"
description: "Verify depth and per-collection limits apply across fragments and nested fields."
tags: [graphql, api, resource-limits]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/GraphQL_Cheat_Sheet.md"
    title: "OWASP — GraphQL Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Bound query depth and result breadth

## When it applies

Nested selections can expand into excessive resolver work.

## What to check

Verify depth and per-collection limits apply across fragments and nested fields.
