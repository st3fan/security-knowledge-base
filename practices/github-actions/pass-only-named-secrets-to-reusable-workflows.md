---
type: SecurityPractice
title: "Pass only named secrets to reusable workflows"
description: "Replace broad secret inheritance with explicit mappings and verify the callee needs each value."
tags: [github-actions, cicd, secrets]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/GitHub_Actions_Security_Cheat_Sheet.md"
    title: "OWASP — GitHub Actions Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Pass only named secrets to reusable workflows

## When it applies

Implicit inheritance can disclose unrelated caller credentials.

## What to check

Replace broad secret inheritance with explicit mappings and verify the callee needs
each value.
