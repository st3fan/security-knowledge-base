---
type: SecurityPractice
title: "Bind dynamic statements inside procedures"
description: "Inspect procedure bodies for dynamic SQL and verify data travels through bind variables at execution."
tags: [sql, injection]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Query_Parameterization_Cheat_Sheet.md"
    title: "OWASP — Query Parameterization Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.md"
    title: "OWASP — SQL Injection Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Bind dynamic statements inside procedures

## When it applies

Stored procedures can concatenate values into executable SQL.

## What to check

Inspect procedure bodies for dynamic SQL and verify data travels through bind
variables at execution.
