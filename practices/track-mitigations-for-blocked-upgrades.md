---
type: SecurityPractice
title: "Track mitigations for blocked upgrades"
description: "Document the temporary workaround, verify it limits exposure and assign responsibility for upgrading or replacing the dependency."
tags: [dependencies, vulnerability-management]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.md"
    title: "OWASP — Vulnerable Dependency Management Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Track mitigations for blocked upgrades

## When it applies

An incompatible or missing fix can leave vulnerable functionality reachable.

## What to check

Document the temporary workaround, verify it limits exposure and assign
responsibility for upgrading or replacing the dependency.
