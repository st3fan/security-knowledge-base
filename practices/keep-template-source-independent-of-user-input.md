---
type: SecurityPractice
title: "Keep template source independent of user input"
description: "Load a trusted template and pass dynamic values only as data."
tags: [injection]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Server_Side_Template_Injection_Prevention_Cheat_Sheet.md"
    title: "OWASP — Server-Side Template Injection Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Keep template source independent of user input

## When it applies

Compiling user-controlled text can turn input into template expressions.

## What to check

Load a trusted template and pass dynamic values only as data. Check that no second
compilation interprets the rendered text.
