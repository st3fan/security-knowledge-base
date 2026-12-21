---
type: SecurityPractice
title: "Minimize propagated identity attributes"
description: "Compare forwarded attributes with each recipient’s authorization needs and omit unrelated profile fields."
tags: [microservices, authentication, privacy]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Identity_Propagation_Patterns_Cheat_Sheet.md"
    title: "OWASP — Identity Propagation Patterns Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Minimize propagated identity attributes

## When it applies

Downstream services may receive unnecessary personal data.

## What to check

Compare forwarded attributes with each recipient’s authorization needs and omit
unrelated profile fields.
