---
type: SecurityPractice
title: "Disable persisted checkout credentials"
description: "Keep checkout credentials out of later steps unless authenticated Git operations require them."
tags: [github-actions, cicd, secrets]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/GitHub_Actions_Security_Cheat_Sheet.md"
    title: "OWASP — GitHub Actions Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Disable persisted checkout credentials

## When it applies

Later steps can reuse an authenticated checkout.

## What to check

Set `persist-credentials: false` unless a later Git operation requires authentication.
For an exception, identify the command that needs access and review which other
steps can use the same credential before cleanup.
