---
type: SecurityPractice
title: "Handle asynchronous failures explicitly"
description: "Verify promise chains and asynchronous handlers propagate failures to a controlled error path."
tags: [javascript, typescript, error-handling]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/JavaScript_and_TypeScript_Security_Cheat_Sheet.md"
    title: "OWASP — JavaScript and TypeScript Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Handle asynchronous failures explicitly

## When it applies

A rejected promise can skip error checks or interrupt processing.

## What to check

Verify promise chains and asynchronous handlers propagate failures to a controlled
error path.
