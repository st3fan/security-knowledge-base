---
type: SecurityPractice
title: "Clear model job artifacts at teardown"
description: "Inspect the worker after normal completion and cancellation for checkpoints, prompt logs and temporary artifacts."
tags: [ai, machine-learning, privacy]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Secure_AI_Model_Ops_Cheat_Sheet.md"
    title: "OWASP — Secure AI/ML Model Ops Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Clear model job artifacts at teardown

## When it applies

A subsequent workload could recover cached embeddings or private prompts.

## What to check

Inspect the worker after normal completion and cancellation for checkpoints, prompt
logs and temporary artifacts.
