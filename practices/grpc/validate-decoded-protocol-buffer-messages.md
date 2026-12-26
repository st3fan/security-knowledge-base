---
type: SecurityPractice
title: "Validate decoded protocol buffer messages"
description: "Check allowed ranges, lengths and field combinations before processing each message."
tags: [grpc, api, input-validation]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/gRPC_Security_Cheat_Sheet.md"
    title: "OWASP — gRPC Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Validate decoded protocol buffer messages

## When it applies

Successful decoding does not establish acceptable business values.

## What to check

Check allowed ranges, lengths and field combinations before processing each message.
