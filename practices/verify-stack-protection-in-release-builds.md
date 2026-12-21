---
type: SecurityPractice
title: "Verify stack protection in release builds"
description: "Check effective compiler settings and inspect the resulting binary for platform stack protection."
tags: [c, cpp, memory-safety]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/C-Based_Toolchain_Hardening_Cheat_Sheet.md"
    title: "OWASP — C-Based Toolchain Hardening Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Verify stack protection in release builds

## When it applies

Release flags can omit stack corruption protections.

## What to check

Check effective compiler settings and inspect the resulting binary for platform
stack protection.
