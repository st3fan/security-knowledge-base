---
type: SecurityPractice
title: "Isolate frontends with unequal trust"
description: "Use separate origins and sandboxed frames when features require distinct trust boundaries."
tags: [web, javascript]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Micro_Frontend_Security_Cheat_Sheet.md"
    title: "OWASP — Micro-Frontend Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Isolate frontends with unequal trust

## When it applies

Code sharing one page can access common privileges and state.

## What to check

Use separate origins and sandboxed frames when features require distinct trust
boundaries.
