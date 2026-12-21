---
type: SecurityPractice
title: "Protect collected logs against modification"
description: "Separate log writers from readers and administrators."
tags: [logging, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Logging_Cheat_Sheet.md"
    title: "OWASP — Logging Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Protect collected logs against modification

## When it applies

An application compromise may erase the evidence.

## What to check

Separate log writers from readers and administrators. Verify writers cannot modify
archived records.
