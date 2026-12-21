---
type: SecurityPractice
title: "Include response variants in cache keys"
description: "Compare inputs affecting the response with key construction and Vary handling."
tags: [web]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Web_Cache_Security_Cheat_Sheet.md"
    title: "OWASP — Web Cache Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Include response variants in cache keys

## When it applies

Distinct requests may share one cached representation.

## What to check

Compare inputs affecting the response with key construction and Vary handling.
Bypass caching when isolation cannot be guaranteed.
