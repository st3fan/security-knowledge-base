---
type: SecurityPractice
title: "Retire password grants"
description: "Inspect supported grant types and reject direct resource-owner password exchange."
tags: [oauth, authentication]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/OAuth2_Cheat_Sheet.md"
    title: "OWASP — OAuth 2.0 Protocol Cheatsheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Retire password grants

## When it applies

Collecting user passwords in clients defeats centralized authentication controls.

## What to check

Inspect supported grant types and reject direct resource-owner password exchange.
