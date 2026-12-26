---
type: SecurityPractice
title: "Restrict workloads to authorized images"
description: "Check admission policy verifies image provenance and rejects artifacts from unauthorized sources."
tags: [kubernetes, infrastructure, supply-chain]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Kubernetes_Security_Cheat_Sheet.md"
    title: "OWASP — Kubernetes Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Restrict workloads to authorized images

## When it applies

Deployments can pull unreviewed code.

## What to check

Check admission policy verifies image provenance and rejects artifacts from
unauthorized sources.
