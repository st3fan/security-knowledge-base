---
type: SecurityPractice
title: "Use separate database principals"
description: "Inspect grants per application and environment."
tags: [data-storage, authorization, nosql]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Database_Security_Cheat_Sheet.md"
    title: "OWASP — Database Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/NoSQL_Security_Cheat_Sheet.md"
    title: "OWASP — NoSQL Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.md"
    title: "OWASP — SQL Injection Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Use separate database principals

## When it applies

A shared administrative login gives every application the same authority.

## What to check

Inspect grants per application and environment. Limit runtime access to required
objects and operations.
