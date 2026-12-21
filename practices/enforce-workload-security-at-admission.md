---
type: SecurityPractice
title: "Enforce workload security at admission"
description: "Verify namespace admission rules reject a noncompliant pod instead of merely logging a warning."
tags: [kubernetes, infrastructure, configuration]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Kubernetes_Security_Cheat_Sheet.md"
    title: "OWASP — Kubernetes Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Enforce workload security at admission

## When it applies

Manifest review alone cannot prevent privileged deployments.

## What to check

Verify namespace admission rules reject a noncompliant pod instead of merely logging
a warning.
