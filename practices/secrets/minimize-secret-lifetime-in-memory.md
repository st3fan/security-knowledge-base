---
type: SecurityPractice
title: "Minimize secret lifetime in memory"
description: "Inspect sensitive buffers for unnecessary copies and clear mutable storage promptly where supported."
tags: [secrets]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Secrets_Management_Cheat_Sheet.md"
    title: "OWASP — Secrets Management Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Minimize secret lifetime in memory

## When it applies

Long-lived copies may appear in diagnostic dumps.

## What to check

Inspect sensitive buffers for unnecessary copies and clear mutable storage promptly
where supported.
