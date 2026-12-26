---
type: SecurityPractice
title: "Escape directory search filter values"
description: "Use a filter-specific encoder or safe builder for each variable and test literal special characters."
tags: [ldap, injection]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/LDAP_Injection_Prevention_Cheat_Sheet.md"
    title: "OWASP — LDAP Injection Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Escape directory search filter values

## When it applies

Filter metacharacters can change directory matching.

## What to check

Use a filter-specific encoder or safe builder for each variable and test literal
special characters.
