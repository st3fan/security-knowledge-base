---
type: SecurityPractice
title: "Set cluster resource quotas"
description: "Check namespace quotas and container limits against runtime consumption."
tags: [kubernetes, infrastructure, resource-limits]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Kubernetes_Security_Cheat_Sheet.md"
    title: "OWASP — Kubernetes Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Set cluster resource quotas

## When it applies

One workload can monopolize shared capacity.

## What to check

Check namespace quotas and container limits against runtime consumption.
