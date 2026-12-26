---
type: SecurityPractice
title: "Render access rules for human review"
description: "Generate a readable role-by-feature table from the test inputs and ask access owners to verify allowed combinations."
tags: [authorization, security-testing]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Authorization_Testing_Automation_Cheat_Sheet.md"
    title: "OWASP — Authorization Testing Automation Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Render access rules for human review

## When it applies

Machine-readable expectations can encode incorrect business decisions.

## What to check

Generate a readable role-by-feature table from the test inputs and ask access owners
to verify allowed combinations.
