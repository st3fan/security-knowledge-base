---
type: SecurityPractice
title: "Test tenant isolation across operations"
description: "Use fixtures in two tenants and verify cross-tenant reads, changes and lists cannot disclose or modify foreign records."
tags: [authorization, security-testing, multi-tenancy]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Authorization_Regression_Testing_Cheat_Sheet.md"
    title: "OWASP — Authorization Regression Testing Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.md"
    title: "OWASP — Multi-Tenant Application Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Test tenant isolation across operations

## When it applies

A valid session may reach another tenant’s data.

## What to check

Use fixtures in two tenants and verify cross-tenant reads, changes and lists cannot
disclose or modify foreign records.
