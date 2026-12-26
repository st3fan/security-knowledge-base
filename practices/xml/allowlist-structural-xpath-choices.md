---
type: SecurityPractice
title: "Allowlist structural XPath choices"
description: "Map requested fields to predefined paths and reject unknown structural selections."
tags: [xml, injection, input-validation]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/XPath_Injection_Prevention_Cheat_Sheet.md"
    title: "OWASP — XPath Injection Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Allowlist structural XPath choices

## When it applies

Variables cannot safely represent arbitrary query structure.

## What to check

Map requested fields to predefined paths and reject unknown structural selections.
