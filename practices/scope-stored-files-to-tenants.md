---
type: SecurityPractice
title: "Scope stored files to tenants"
description: "Check storage paths and authorization on download against the verified tenant."
tags: [multi-tenancy, authorization, file-handling]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.md"
    title: "OWASP — Multi-Tenant Application Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Scope stored files to tenants

## When it applies

A shared object store can expose another tenant’s files.

## What to check

Check storage paths and authorization on download against the verified tenant.
