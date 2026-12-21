---
type: SecurityPractice
title: "Run deployment checks against production settings"
description: "Run `check --deploy` with the production configuration and resolve security warnings before release."
tags: [django, python, web, configuration]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Django_Security_Cheat_Sheet.md"
    title: "OWASP — Django Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Run deployment checks against production settings

## When it applies

Local settings can hide deployment-specific warnings.

## What to check

Run `check --deploy` with the production configuration and resolve security warnings
before release.
