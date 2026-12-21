---
type: SecurityPractice
title: "Restrict inference API consumption"
description: "Check authentication and per-caller usage budgets before scheduling expensive model work."
tags: [ai, machine-learning, resource-limits]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Secure_AI_Model_Ops_Cheat_Sheet.md"
    title: "OWASP — Secure AI/ML Model Ops Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Restrict inference API consumption

## When it applies

Unbounded inference can expose costly model capacity.

## What to check

Check authentication and per-caller usage budgets before scheduling expensive model
work.
