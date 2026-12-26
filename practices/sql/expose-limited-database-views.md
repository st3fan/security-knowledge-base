---
type: SecurityPractice
title: "Expose limited database views"
description: "Grant access to a restricted view and verify the application principal lacks direct access to excluded base data."
tags: [sql, injection, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.md"
    title: "OWASP — SQL Injection Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Expose limited database views

## When it applies

An application may need only a subset of sensitive table columns.

## What to check

Grant access to a restricted view and verify the application principal lacks direct
access to excluded base data.
