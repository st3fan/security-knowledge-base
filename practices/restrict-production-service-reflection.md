---
type: SecurityPractice
title: "Restrict production service reflection"
description: "Verify production reflection is disabled or limited to authorized diagnostic clients."
tags: [grpc, api, configuration]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/gRPC_Security_Cheat_Sheet.md"
    title: "OWASP — gRPC Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Restrict production service reflection

## When it applies

Reflection can expose an internal service contract unnecessarily.

## What to check

Verify production reflection is disabled or limited to authorized diagnostic
clients.
