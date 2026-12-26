---
type: SecurityPractice
title: "Test logging outages"
description: "Simulate write failure and verify safe application behavior and an observable logging fault."
tags: [logging, error-handling]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Logging_Cheat_Sheet.md"
    title: "OWASP — Logging Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Test logging outages

## When it applies

A full disk or disconnected collector can disable normal processing.

## What to check

Simulate write failure and verify safe application behavior and an observable
logging fault.
