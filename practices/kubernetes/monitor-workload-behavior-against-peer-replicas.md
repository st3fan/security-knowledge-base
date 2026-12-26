---
type: SecurityPractice
title: "Monitor workload behavior against peer replicas"
description: "Compare activity across replicas of the same deployment and verify deviations reach monitoring."
tags: [kubernetes, infrastructure, logging]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Kubernetes_Security_Cheat_Sheet.md"
    title: "OWASP — Kubernetes Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Monitor workload behavior against peer replicas

## When it applies

Unexpected process or network activity in one replica may indicate a runtime
compromise.

## What to check

Compare activity across replicas of the same deployment and verify deviations reach
monitoring.
