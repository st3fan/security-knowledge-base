---
type: SecurityPractice
title: "Partition model caches by tenant"
description: "Check that cache keys and retrieval namespaces include authenticated tenant identity."
tags: [ai, advertising, multi-tenancy]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/AI-Powered_Advertising_Systems_Security_Cheat_Sheet.md"
    title: "OWASP — AI-Powered Advertising Systems Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Partition model caches by tenant

## When it applies

Shared inference state can reveal another advertiser’s context.

## What to check

Check that cache keys and retrieval namespaces include authenticated tenant
identity. Repeat identical queries across tenants.
