---
type: SecurityPractice
title: "Exercise native tests with sanitizers"
description: "Confirm instrumented tests execute representative paths and fail on sanitizer reports."
tags: [c, cpp, memory-safety, security-testing]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/C-Based_Toolchain_Hardening_Cheat_Sheet.md"
    title: "OWASP — C-Based Toolchain Hardening Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Exercise native tests with sanitizers

## When it applies

Memory errors can remain invisible in ordinary test builds.

## What to check

Confirm instrumented tests execute representative paths and fail on sanitizer
reports.
