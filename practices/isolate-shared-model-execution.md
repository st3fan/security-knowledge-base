---
type: SecurityPractice
title: "Isolate shared model execution"
description: "Verify runtime and accelerator allocation separate workloads with different trust levels."
tags: [ai, machine-learning, infrastructure]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Secure_AI_Model_Ops_Cheat_Sheet.md"
    title: "OWASP — Secure AI/ML Model Ops Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Isolate shared model execution

## When it applies

Concurrent workloads can expose sensitive inputs through shared hardware.

## What to check

Verify runtime and accelerator allocation separate workloads with different trust
levels.
