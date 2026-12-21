---
type: SecurityPractice
title: "Intersect access predicates with business filters"
description: "Inspect generated queries for logical conjunction of tenant, policy and user predicates."
tags: [authorization, multi-tenancy]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Authorization_Decisions_And_Output_Handling_Cheat_Sheet.md"
    title: "OWASP — Authorization Decisions and Output Handling Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Intersect access predicates with business filters

## When it applies

An optional search filter can widen an authorized result set.

## What to check

Inspect generated queries for logical conjunction of tenant, policy and user
predicates.
