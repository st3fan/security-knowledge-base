---
type: SecurityPractice
title: "Scope virtual patches to affected inputs"
description: "Identify the affected route, parameter and expected input structure."
tags: [vulnerability-management, input-validation]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Virtual_Patching_Cheat_Sheet.md"
    title: "OWASP — Virtual Patching Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Scope virtual patches to affected inputs

## When it applies

A broad temporary rule can disrupt legitimate operations.

## What to check

Identify the affected route, parameter and expected input structure. Prefer a
positive rule matching valid traffic.
