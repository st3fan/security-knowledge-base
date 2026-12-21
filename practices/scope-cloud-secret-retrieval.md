---
type: SecurityPractice
title: "Scope cloud secret retrieval"
description: "Inspect identity policies against exact secret resources and operations."
tags: [cloud, secrets, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Cloud_Secrets_Management_Cheat_Sheet.md"
    title: "OWASP — Cloud Secrets Management Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Scope cloud secret retrieval

## When it applies

Workloads can inherit access to unrelated secrets.

## What to check

Inspect identity policies against exact secret resources and operations. Test denial
for a neighboring workload.
