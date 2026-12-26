---
type: SecurityPractice
title: "Avoid untrusted pickle inputs"
description: "Inspect model, cache and file loaders for pickle-capable functions."
tags: [deserialization, python]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Deserialization_Cheat_Sheet.md"
    title: "OWASP — Deserialization Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Secure_AI_Model_Ops_Cheat_Sheet.md"
    title: "OWASP — Secure AI/ML Model Ops Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Avoid untrusted pickle inputs

## When it applies

Loading a pickle can execute code during reconstruction.

## What to check

Inspect model, cache and file loaders for pickle-capable functions. Reject untrusted
inputs before loading.
