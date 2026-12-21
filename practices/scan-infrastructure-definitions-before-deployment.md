---
type: SecurityPractice
title: "Scan infrastructure definitions before deployment"
description: "Verify the pipeline evaluates proposed resources against security rules before applying them."
tags: [infrastructure, cloud, cicd]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Infrastructure_as_Code_Security_Cheat_Sheet.md"
    title: "OWASP — Infrastructure as Code Security Cheatsheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Scan infrastructure definitions before deployment

## When it applies

Insecure permissions can propagate across an entire fleet.

## What to check

Verify the pipeline evaluates proposed resources against security rules before
applying them.
