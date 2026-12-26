---
type: SecurityPractice
title: "Prioritize vulnerable components by exposure"
description: "Compare current exploitation evidence with deployed versions, reachable code paths and exposure when ordering fixes."
tags: [dependencies, vulnerability-management]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.md"
    title: "OWASP — Vulnerable Dependency Management Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Prioritize vulnerable components by exposure

## When it applies

Severity alone ignores actual use and known exploitation.

## What to check

Compare current exploitation evidence with deployed versions, reachable code paths
and exposure when ordering fixes.
