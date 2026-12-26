---
type: SecurityPractice
title: "Limit access to log readers"
description: "Review read grants on collectors, dashboards and archives and verify access follows the intended support roles."
tags: [logging, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Logging_Cheat_Sheet.md"
    title: "OWASP — Logging Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Limit access to log readers

## When it applies

Operational records may expose sensitive metadata to unrelated staff.

## What to check

Review read grants on collectors, dashboards and archives and verify access follows
the intended support roles.
