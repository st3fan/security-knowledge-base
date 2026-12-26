---
type: SecurityPractice
title: "Restrict vehicle diagnostic functions"
description: "Check production debug settings and require authorization for enabled repair operations."
tags: [automotive, embedded, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Automotive_Security_Cheat_Sheet.md"
    title: "OWASP — Automotive Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Restrict vehicle diagnostic functions

## When it applies

Physical access alone can expose service commands.

## What to check

Check production debug settings and require authorization for enabled repair
operations.
