---
type: SecurityPractice
title: "Generate opaque session identifiers"
description: "Use a secure framework generator with sufficient random entropy and keep identity and privileges server-side."
tags: [sessions, web]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Session_Management_Cheat_Sheet.md"
    title: "OWASP — Session Management Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Generate opaque session identifiers

## When it applies

Predictable or meaningful identifiers can reveal account information.

## What to check

Use a secure framework generator with sufficient random entropy and keep identity
and privileges server-side.
