---
type: SecurityPractice
title: "Bind propagated permissions to the request"
description: "Verify the context source and its binding to the principal, operation and resource at the consumer."
tags: [authorization, microservices]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Authorization_Patterns_Cheat_Sheet.md"
    title: "OWASP — Authorization Patterns Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Bind propagated permissions to the request

## When it applies

Authorization context may be reused outside its intended scope.

## What to check

Verify the context source and its binding to the principal, operation and resource
at the consumer.
