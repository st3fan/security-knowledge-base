---
type: SecurityPractice
title: "Curate shared automation components"
description: "Trace common operations to maintained shared definitions and verify consumers receive reviewed updates."
tags: [github-actions, cicd, supply-chain]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/GitHub_Actions_Security_Cheat_Sheet.md"
    title: "OWASP — GitHub Actions Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Curate shared automation components

## When it applies

Copied workflows can miss security fixes.

## What to check

Trace common operations to maintained shared definitions and verify consumers
receive reviewed updates.
