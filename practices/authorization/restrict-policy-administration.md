---
type: SecurityPractice
title: "Restrict policy administration"
description: "Check that only authorized administrators can publish rules and that changes are attributable."
tags: [authorization, logging]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Authorization_Policy_And_Data_Distribution_Cheat_Sheet.md"
    title: "OWASP — Authorization Policy and Data Distribution Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Restrict policy administration

## When it applies

Control over policy writes can confer access to protected data.

## What to check

Check that only authorized administrators can publish rules and that changes are
attributable.
