---
type: SecurityPractice
title: "Release idle connection resources"
description: "Check read and idle timeouts and confirm abandoned connections release worker capacity."
tags: [resource-limits, networking]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Denial_of_Service_Cheat_Sheet.md"
    title: "OWASP — Denial of Service Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Release idle connection resources

## When it applies

Slow clients can occupy finite worker pools.

## What to check

Check read and idle timeouts and confirm abandoned connections release worker
capacity.
