---
type: SecurityPractice
title: "Scope cloud roles per workload"
description: "Trace effective role assignments to the exact resources and operations each workload needs."
tags: [cloud, infrastructure, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Secure_Cloud_Architecture_Cheat_Sheet.md"
    title: "OWASP — Cloud Architecture Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Workload_Identity_Federation_Cheat_Sheet.md"
    title: "OWASP — Workload Identity Federation Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Scope cloud roles per workload

## When it applies

One shared instance role can grant unrelated services excessive privileges.

## What to check

Trace effective role assignments to the exact resources and operations each workload
needs.
