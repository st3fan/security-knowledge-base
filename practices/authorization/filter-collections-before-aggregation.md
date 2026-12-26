---
type: SecurityPractice
title: "Filter collections before aggregation"
description: "Apply the authorization restriction to the underlying query before pagination, counts, searches and exports."
tags: [authorization, data-storage]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Authorization_Decisions_And_Output_Handling_Cheat_Sheet.md"
    title: "OWASP — Authorization Decisions and Output Handling Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Filter collections before aggregation

## When it applies

Counts and exports can reveal hidden records.

## What to check

Apply the authorization restriction to the underlying query before pagination,
counts, searches and exports.
