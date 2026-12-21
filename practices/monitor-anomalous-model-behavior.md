---
type: SecurityPractice
title: "Monitor anomalous model behavior"
description: "Check inference monitoring captures anomalous usage and output trends without retaining sensitive prompts."
tags: [ai, machine-learning, logging]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Secure_AI_Model_Ops_Cheat_Sheet.md"
    title: "OWASP — Secure AI/ML Model Ops Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Monitor anomalous model behavior

## When it applies

A deployed model can drift from expected security behavior.

## What to check

Check inference monitoring captures anomalous usage and output trends without
retaining sensitive prompts.
