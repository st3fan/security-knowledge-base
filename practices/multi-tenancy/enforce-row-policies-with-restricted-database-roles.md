---
type: SecurityPractice
title: "Enforce row policies with restricted database roles"
description: "Inspect runtime database roles and test isolation using the application’s actual connection identity."
tags: [multi-tenancy, authorization, sql]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.md"
    title: "OWASP — Multi-Tenant Application Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Enforce row policies with restricted database roles

## When it applies

A privileged connection can bypass tenant row filters.

## What to check

Inspect runtime database roles and test isolation using the application’s actual
connection identity.
