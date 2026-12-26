---
type: SecurityPractice
title: "Limit XML expansion and nesting"
description: "Configure parser limits for depth and expanded content and test rejection before excessive allocation."
tags: [xml, input-validation, resource-limits]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/XML_Security_Cheat_Sheet.md"
    title: "OWASP — XML Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Limit XML expansion and nesting

## When it applies

A small document can expand into a large in-memory structure.

## What to check

Configure parser limits for depth and expanded content and test rejection before
excessive allocation.
