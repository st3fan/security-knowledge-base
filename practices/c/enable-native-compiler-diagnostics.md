---
type: SecurityPractice
title: "Enable native compiler diagnostics"
description: "Inspect effective compiler warnings and verify CI treats critical diagnostics as build failures."
tags: [c, cpp, memory-safety, cicd]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/C-Based_Toolchain_Hardening_Cheat_Sheet.md"
    title: "OWASP — C-Based Toolchain Hardening Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Enable native compiler diagnostics

## When it applies

Unsafe conversions and format errors can reach production.

## What to check

Inspect effective compiler warnings and verify CI treats critical diagnostics as
build failures.
