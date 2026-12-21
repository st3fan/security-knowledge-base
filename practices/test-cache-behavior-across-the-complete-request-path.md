---
type: SecurityPractice
title: "Test cache behavior across the complete request path"
description: "Warm the deployed cache as one user and request the same resource as another."
tags: [web, security-testing]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Web_Cache_Security_Cheat_Sheet.md"
    title: "OWASP — Web Cache Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Test cache behavior across the complete request path

## When it applies

A proxy can override application caching policy.

## What to check

Warm the deployed cache as one user and request the same resource as another.
Inspect each layer’s response and cache status.
