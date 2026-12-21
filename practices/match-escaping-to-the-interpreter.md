---
type: SecurityPractice
title: "Match escaping to the interpreter"
description: "When binding is unavailable verify the encoder targets the exact grammar and insertion context."
tags: [injection, output-encoding]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Injection_Prevention_Cheat_Sheet.md"
    title: "OWASP — Injection Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Match escaping to the interpreter

## When it applies

Escaping for one grammar can leave another parser exposed.

## What to check

When binding is unavailable verify the encoder targets the exact grammar and
insertion context.
