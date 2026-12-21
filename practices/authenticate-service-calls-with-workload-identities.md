---
type: SecurityPractice
title: "Authenticate service calls with workload identities"
description: "Check mutual TLS verifies a distinct workload identity at both ends of each protected service connection."
tags: [authentication, microservices, tls, grpc]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Authentication_Patterns_Cheat_Sheet.md"
    title: "OWASP — Authentication Patterns Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Microservices_Security_Cheat_Sheet.md"
    title: "OWASP — Microservices Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Zero_Trust_Architecture_Cheat_Sheet.md"
    title: "OWASP — Zero Trust Architecture Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/gRPC_Security_Cheat_Sheet.md"
    title: "OWASP — gRPC Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Authenticate service calls with workload identities

## When it applies

A trusted network node can host several unrelated services.

## What to check

Check mutual TLS verifies a distinct workload identity at both ends of each
protected service connection.
