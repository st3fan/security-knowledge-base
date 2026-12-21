---
type: SecurityPractice
title: "Keep security checks outside assertions"
description: "Build with assertions disabled and verify invalid inputs still trigger runtime rejection."
tags: [c, cpp, memory-safety]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/C-Based_Toolchain_Hardening_Cheat_Sheet.md"
    title: "OWASP — C-Based Toolchain Hardening Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Keep security checks outside assertions

## When it applies

Release builds may remove assertions entirely.

## What to check

Build with assertions disabled and verify invalid inputs still trigger runtime
rejection.
