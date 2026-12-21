---
type: SecurityPractice
title: "Partition application caches by tenant"
description: "Include verified tenant identity in cache keys and test reads after another tenant warms the cache."
tags: [multi-tenancy, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.md"
    title: "OWASP — Multi-Tenant Application Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Web_Cache_Security_Cheat_Sheet.md"
    title: "OWASP — Web Cache Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Partition application caches by tenant

## When it applies

Identical object keys can collide across customers.

## What to check

Include verified tenant identity in cache keys and test reads after another tenant
warms the cache.
