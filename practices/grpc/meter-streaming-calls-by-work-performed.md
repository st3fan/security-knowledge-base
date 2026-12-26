---
type: SecurityPractice
title: "Meter streaming calls by work performed"
description: "Check how per-client quotas account for streamed messages and concurrent operations under sustained load."
tags: [grpc, api, resource-limits]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/gRPC_Security_Cheat_Sheet.md"
    title: "OWASP — gRPC Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Meter streaming calls by work performed

## When it applies

A single long-lived stream can evade request-count limits.

## What to check

Check how per-client quotas account for streamed messages and concurrent operations
under sustained load.
