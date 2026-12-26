---
type: SecurityPractice
title: "Bound socket workload per client"
description: "Verify connection quotas, message size ceilings and rate limits are enforced under load."
tags: [websockets, web, resource-limits]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/WebSocket_Security_Cheat_Sheet.md"
    title: "OWASP — WebSocket Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Bound socket workload per client

## When it applies

A persistent client can hold resources or flood handlers.

## What to check

Verify connection quotas, message size ceilings and rate limits are enforced under
load.
