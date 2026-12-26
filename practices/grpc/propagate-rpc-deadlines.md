---
type: SecurityPractice
title: "Propagate RPC deadlines"
description: "Check calls use bounded deadlines and cancellation reaches downstream work."
tags: [grpc, api, resource-limits]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/gRPC_Security_Cheat_Sheet.md"
    title: "OWASP — gRPC Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Propagate RPC deadlines

## When it applies

A stalled dependency can retain work after its caller has stopped waiting.

## What to check

Check calls use bounded deadlines and cancellation reaches downstream work.
