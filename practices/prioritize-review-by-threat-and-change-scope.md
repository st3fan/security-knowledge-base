---
type: SecurityPractice
title: "Prioritize review by threat and change scope"
description: "Identify changed assets, callers and downstream consumers before choosing manual review paths."
tags: [code-review, threat-modeling]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Secure_Code_Review_Cheat_Sheet.md"
    title: "OWASP — Secure Code Review Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Prioritize review by threat and change scope

## When it applies

A small diff can affect a high-impact trust boundary.

## What to check

Identify changed assets, callers and downstream consumers before choosing manual
review paths.
