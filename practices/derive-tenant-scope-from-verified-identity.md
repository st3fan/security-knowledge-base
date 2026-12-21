---
type: SecurityPractice
title: "Derive tenant scope from verified identity"
description: "Resolve tenant membership from authenticated context and reject any conflicting tenant selection."
tags: [multi-tenancy, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.md"
    title: "OWASP — Multi-Tenant Application Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Derive tenant scope from verified identity

## When it applies

A request header alone can select another customer’s data.

## What to check

Resolve tenant membership from authenticated context and reject any conflicting
tenant selection.
