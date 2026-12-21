---
type: SecurityPractice
title: "Disable legacy prototype accessors where feasible"
description: "Check compatible server runtimes disable the legacy prototype accessor while retaining separate key validation."
tags: [javascript, input-validation, nodejs]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Prototype_Pollution_Prevention_Cheat_Sheet.md"
    title: "OWASP — Prototype Pollution Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Disable legacy prototype accessors where feasible

## When it applies

An unnecessary runtime accessor broadens mutation paths.

## What to check

Check compatible server runtimes disable the legacy prototype accessor while
retaining separate key validation.
