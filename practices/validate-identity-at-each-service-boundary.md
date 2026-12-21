---
type: SecurityPractice
title: "Validate identity at each service boundary"
description: "Check the consuming service validates issuer, audience, authenticity and validity period before accepting identity."
tags: [microservices, authentication]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Identity_Propagation_Patterns_Cheat_Sheet.md"
    title: "OWASP — Identity Propagation Patterns Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Validate identity at each service boundary

## When it applies

A downstream service may trust claims meant for a different recipient.

## What to check

Check the consuming service validates issuer, audience, authenticity and validity
period before accepting identity.
