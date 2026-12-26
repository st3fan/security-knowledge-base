---
type: SecurityPractice
title: "Correlate service activity across requests"
description: "Verify a request can be traced across service boundaries without exposing credentials."
tags: [microservices, logging, grpc]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Microservices_Security_Cheat_Sheet.md"
    title: "OWASP — Microservices Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/gRPC_Security_Cheat_Sheet.md"
    title: "OWASP — gRPC Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Correlate service activity across requests

## When it applies

A single operation can span multiple independent logs.

## What to check

Verify a request can be traced across service boundaries without exposing
credentials.
