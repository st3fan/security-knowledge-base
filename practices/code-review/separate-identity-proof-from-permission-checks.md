---
type: SecurityPractice
title: "Separate identity proof from permission checks"
description: "Identify the authenticated principal and locate the distinct decision authorizing that principal’s action on the resource."
tags: [code-review, authentication, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Security_Terminology_Cheat_Sheet.md"
    title: "OWASP — Security Terminology Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Separate identity proof from permission checks

## When it applies

An authenticated caller may still lack access to a particular operation.

## What to check

Identify the authenticated principal and locate the distinct decision authorizing
that principal’s action on the resource.
