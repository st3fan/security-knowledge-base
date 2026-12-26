---
type: SecurityPractice
title: "Scope tenant settings to database transactions"
description: "Set tenant context within the transaction and verify cleanup after both commit and rollback."
tags: [multi-tenancy, authorization, sql]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.md"
    title: "OWASP — Multi-Tenant Application Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Scope tenant settings to database transactions

## When it applies

Connection pools may reuse a previous customer’s context.

## What to check

Set tenant context within the transaction and verify cleanup after both commit and
rollback.
