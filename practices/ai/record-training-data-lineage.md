---
type: SecurityPractice
title: "Record training data lineage"
description: "Verify each model release identifies approved data versions and preprocessing steps."
tags: [ai, machine-learning, supply-chain]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Secure_AI_Model_Ops_Cheat_Sheet.md"
    title: "OWASP — Secure AI/ML Model Ops Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Record training data lineage

## When it applies

Unexpected training inputs can change model behavior without a code change.

## What to check

Verify each model release identifies approved data versions and preprocessing steps.
