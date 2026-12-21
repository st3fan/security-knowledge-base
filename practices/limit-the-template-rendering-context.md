---
type: SecurityPractice
title: "Limit the template rendering context"
description: "Pass only required primitive values or purpose-built view objects and disable unnecessary engine features."
tags: [injection]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Server_Side_Template_Injection_Prevention_Cheat_Sheet.md"
    title: "OWASP — Server-Side Template Injection Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Limit the template rendering context

## When it applies

Rich application objects can expose sensitive methods or data.

## What to check

Pass only required primitive values or purpose-built view objects and disable
unnecessary engine features.
