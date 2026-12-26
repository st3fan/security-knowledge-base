---
type: SecurityPractice
title: "Scan workflow changes for exposed secrets"
description: "Check secret scanning covers workflow definitions and referenced scripts with actionable alerts."
tags: [github-actions, cicd, secrets]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/GitHub_Actions_Security_Cheat_Sheet.md"
    title: "OWASP — GitHub Actions Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Scan workflow changes for exposed secrets

## When it applies

Literal credentials can enter version history through automation edits.

## What to check

Check secret scanning covers workflow definitions and referenced scripts with
actionable alerts.
