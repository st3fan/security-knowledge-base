---
type: SecurityPractice
title: "Isolate workload traffic with network policies"
description: "Review default-deny coverage and explicit flows."
tags: [kubernetes, infrastructure, networking]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Kubernetes_Security_Cheat_Sheet.md"
    title: "OWASP — Kubernetes Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Isolate workload traffic with network policies

## When it applies

Pods may reach unrelated services by default.

## What to check

Review default-deny coverage and explicit flows. Test blocked traffic with the
deployed network plugin.
