---
type: SecurityPractice
title: "Budget shared resources per tenant"
description: "Test quotas with two active tenants and confirm heavy usage by one leaves capacity for the other."
tags: [multi-tenancy, authorization, resource-limits]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.md"
    title: "OWASP — Multi-Tenant Application Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Budget shared resources per tenant

## When it applies

One customer can exhaust shared capacity.

## What to check

Test quotas with two active tenants and confirm heavy usage by one leaves capacity
for the other.
