---
type: SecurityPractice
title: "Verify negative cases for workload federation"
description: "Test that an unintended branch, repository or environment cannot obtain production credentials."
tags: [oidc, cicd, cloud, security-testing]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Workload_Identity_Federation_Cheat_Sheet.md"
    title: "OWASP — Workload Identity Federation Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Verify negative cases for workload federation

## When it applies

A successful deployment does not establish that trust is narrow.

## What to check

Test that an unintended branch, repository or environment cannot obtain production
credentials.
