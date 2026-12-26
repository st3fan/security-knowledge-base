---
type: SecurityPractice
title: "Allowlist writable model attributes"
description: "Inspect model assignment rules and map only explicitly editable properties from validated input."
tags: [laravel, php, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Laravel_Cheat_Sheet.md"
    title: "OWASP — Laravel Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Mass_Assignment_Cheat_Sheet.md"
    title: "OWASP — Mass Assignment Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Allowlist writable model attributes

## When it applies

Binding an entire request can overwrite privileged fields.

## What to check

Inspect model assignment rules and map only explicitly editable properties from
validated input.
