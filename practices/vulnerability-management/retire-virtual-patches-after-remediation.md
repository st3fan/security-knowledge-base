---
type: SecurityPractice
title: "Retire virtual patches after remediation"
description: "Track the underlying fix and rerun regression checks before removing the temporary rule."
tags: [vulnerability-management]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Virtual_Patching_Cheat_Sheet.md"
    title: "OWASP — Virtual Patching Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Retire virtual patches after remediation

## When it applies

A temporary perimeter control can obscure an unresolved code defect.

## What to check

Track the underlying fix and rerun regression checks before removing the temporary
rule.
