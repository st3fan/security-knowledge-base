---
type: SecurityPractice
title: "Stage changes to deployed models"
description: "Evaluate the candidate on shadow traffic or a limited rollout before expanding exposure."
tags: [ai, machine-learning]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Secure_AI_Model_Ops_Cheat_Sheet.md"
    title: "OWASP — Secure AI/ML Model Ops Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Stage changes to deployed models

## When it applies

A new model can regress on security behavior despite passing offline tests.

## What to check

Evaluate the candidate on shadow traffic or a limited rollout before expanding
exposure. Verify the rollback criteria are observable.
