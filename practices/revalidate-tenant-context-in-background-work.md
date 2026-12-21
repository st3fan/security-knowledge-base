---
type: SecurityPractice
title: "Revalidate tenant context in background work"
description: "Trace tenant scope from enqueue through worker lookup and verify the worker rejects invalid context."
tags: [multi-tenancy, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.md"
    title: "OWASP — Multi-Tenant Application Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Revalidate tenant context in background work

## When it applies

Queued operations may lose the tenant restriction.

## What to check

Trace tenant scope from enqueue through worker lookup and verify the worker rejects
invalid context.
