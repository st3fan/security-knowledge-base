---
type: SecurityPractice
title: "Restrict node management endpoints"
description: "Verify node agents require authenticated authorized access and are reachable only from intended management networks."
tags: [kubernetes, infrastructure, networking]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Kubernetes_Security_Cheat_Sheet.md"
    title: "OWASP — Kubernetes Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Restrict node management endpoints

## When it applies

Node interfaces can expose workloads outside the normal API path.

## What to check

Verify node agents require authenticated authorized access and are reachable only
from intended management networks.
