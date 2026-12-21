---
type: SecurityPractice
title: "Keep release jobs independent of untrusted caches"
description: "Review release and publishing workflows for implicit and explicit cache restores."
tags: [github-actions, cicd, supply-chain]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/GitHub_Actions_Security_Cheat_Sheet.md"
    title: "OWASP — GitHub Actions Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Keep release jobs independent of untrusted caches

## When it applies

A build cache may supply altered files to a publishing step.

## What to check

Review release and publishing workflows for implicit and explicit cache restores.
Build release inputs from verified sources without shared cache reuse.
