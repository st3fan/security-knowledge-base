---
type: SecurityPractice
title: "Remove module credentials on logout"
description: "Verify logout removes principals and private credentials contributed by the module."
tags: [java, authentication, sessions]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/JAAS_Cheat_Sheet.md"
    title: "OWASP — JAAS Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Remove module credentials on logout

## When it applies

A reused subject can retain rights after sign-out.

## What to check

Verify logout removes principals and private credentials contributed by the module.
