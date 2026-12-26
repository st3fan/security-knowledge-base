---
type: SecurityPractice
title: "Limit RPC message sizes"
description: "Inspect client and server send and receive limits and test rejection of oversized messages."
tags: [grpc, api, resource-limits]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/gRPC_Security_Cheat_Sheet.md"
    title: "OWASP — gRPC Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Limit RPC message sizes

## When it applies

Large messages can consume memory before handler validation.

## What to check

Inspect client and server send and receive limits and test rejection of oversized
messages.
