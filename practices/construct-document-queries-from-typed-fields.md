---
type: SecurityPractice
title: "Construct document queries from typed fields"
description: "Build filters from expected scalar fields using a driver API."
tags: [nosql, data-storage, injection]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/NoSQL_Security_Cheat_Sheet.md"
    title: "OWASP — NoSQL Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Construct document queries from typed fields

## When it applies

Passing raw request objects can introduce query operators.

## What to check

Build filters from expected scalar fields using a driver API. Reject unexpected
nested expressions.
