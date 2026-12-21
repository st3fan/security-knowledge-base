---
type: SecurityPractice
title: "Bind variables in fixed XPath expressions"
description: "Use a compiled expression with variable bindings and verify data containing quotes is treated literally."
tags: [xml, injection]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/XPath_Injection_Prevention_Cheat_Sheet.md"
    title: "OWASP — XPath Injection Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Bind variables in fixed XPath expressions

## When it applies

Concatenated values can alter which nodes a query returns.

## What to check

Use a compiled expression with variable bindings and verify data containing quotes
is treated literally.
