---
type: SecurityPractice
title: "Authorize individual RPC methods"
description: "Inspect interceptors and service handlers for per-method access checks."
tags: [grpc, api, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/gRPC_Security_Cheat_Sheet.md"
    title: "OWASP — gRPC Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Authorize individual RPC methods

## When it applies

One authenticated channel may expose operations with different privileges.

## What to check

Inspect interceptors and service handlers for per-method access checks. Exercise
both unary and streaming operations.
