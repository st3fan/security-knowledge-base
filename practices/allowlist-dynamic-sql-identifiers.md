---
type: SecurityPractice
title: "Allowlist dynamic SQL identifiers"
description: "Map external choices to fixed identifiers or sort directions and reject unknown selections."
tags: [dotnet, web, sql, injection, laravel, php]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/DotNet_Security_Cheat_Sheet.md"
    title: "OWASP — DotNet Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Laravel_Cheat_Sheet.md"
    title: "OWASP — Laravel Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.md"
    title: "OWASP — SQL Injection Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Allowlist dynamic SQL identifiers

## When it applies

Query parameters cannot bind column names or sort keywords.

## What to check

Map external choices to fixed identifiers or sort directions and reject unknown
selections.
