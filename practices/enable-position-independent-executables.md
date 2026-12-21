---
type: SecurityPractice
title: "Enable position independent executables"
description: "Verify compile and link settings produce a relocatable executable on supported targets."
tags: [c, cpp, memory-safety]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/C-Based_Toolchain_Hardening_Cheat_Sheet.md"
    title: "OWASP — C-Based Toolchain Hardening Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Enable position independent executables

## When it applies

Fixed executable placement weakens address randomization.

## What to check

Verify compile and link settings produce a relocatable executable on supported
targets.
