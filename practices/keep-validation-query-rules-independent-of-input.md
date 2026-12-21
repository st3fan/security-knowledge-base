---
type: SecurityPractice
title: "Keep validation query rules independent of input"
description: "Use fixed column names and trusted record identifiers when assembling database validation rules."
tags: [laravel, php, sql, injection]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Laravel_Cheat_Sheet.md"
    title: "OWASP — Laravel Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Keep validation query rules independent of input

## When it applies

User-selected columns or ignored identifiers can alter uniqueness checks.

## What to check

Use fixed column names and trusted record identifiers when assembling database
validation rules.
