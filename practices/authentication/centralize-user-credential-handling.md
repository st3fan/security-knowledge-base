---
type: SecurityPractice
title: "Centralize user credential handling"
description: "For new services check that authentication delegates to a shared identity provider instead of maintaining local password copies."
tags: [authentication, microservices]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Authentication_Patterns_Cheat_Sheet.md"
    title: "OWASP — Authentication Patterns Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Centralize user credential handling

## When it applies

Independent credential stores drift in lifecycle and policy.

## What to check

For new services check that authentication delegates to a shared identity provider
instead of maintaining local password copies.
