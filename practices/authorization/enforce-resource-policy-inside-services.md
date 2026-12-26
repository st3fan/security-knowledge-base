---
type: SecurityPractice
title: "Enforce resource policy inside services"
description: "Verify the service owning the resource enforces access even for calls originating inside the network."
tags: [authorization, microservices]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Authorization_Patterns_Cheat_Sheet.md"
    title: "OWASP — Authorization Patterns Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Microservices_Security_Cheat_Sheet.md"
    title: "OWASP — Microservices Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Enforce resource policy inside services

## When it applies

A gateway often lacks the business data needed for object checks.

## What to check

Verify the service owning the resource enforces access even for calls originating
inside the network.
