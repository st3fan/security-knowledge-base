---
type: SecurityPractice
title: "Route private workloads through controlled egress"
description: "Match subnet routes and egress rules to required external destinations and verify private workloads lack direct public paths."
tags: [cloud, infrastructure, networking]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Secure_Cloud_Architecture_Cheat_Sheet.md"
    title: "OWASP — Cloud Architecture Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Route private workloads through controlled egress

## When it applies

Outbound connections can bypass intended access boundaries.

## What to check

Match subnet routes and egress rules to required external destinations and verify
private workloads lack direct public paths.
