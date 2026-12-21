---
type: SecurityPractice
title: "Record session lifecycle events safely"
description: "Trace creation, renewal and invalidation using a non-reusable correlation value."
tags: [sessions, logging]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Session_Management_Cheat_Sheet.md"
    title: "OWASP — Session Management Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Record session lifecycle events safely

## When it applies

Uncorrelated session events make misuse difficult to investigate.

## What to check

Trace creation, renewal and invalidation using a non-reusable correlation value.
Verify actual bearer identifiers stay out of logs.
