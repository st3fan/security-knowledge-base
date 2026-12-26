---
type: SecurityPractice
title: "Restrict Java object input filters"
description: "Inspect the deserialization filter for allowed classes and graph limits."
tags: [deserialization, java]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Deserialization_Cheat_Sheet.md"
    title: "OWASP — Deserialization Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Restrict Java object input filters

## When it applies

Legacy object streams can load unexpected classes or oversized graphs.

## What to check

Inspect the deserialization filter for allowed classes and graph limits. Exercise
rejection before object use.
