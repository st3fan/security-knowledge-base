---
type: SecurityPractice
title: "Restrict PHP upload settings"
description: "Disable uploads where unused and review request and file size ceilings where enabled."
tags: [php, configuration, resource-limits]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/PHP_Configuration_Cheat_Sheet.md"
    title: "OWASP — PHP Configuration Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Restrict PHP upload settings

## When it applies

Default upload handlers may accept unnecessary or excessive content.

## What to check

Disable uploads where unused and review request and file size ceilings where
enabled.
