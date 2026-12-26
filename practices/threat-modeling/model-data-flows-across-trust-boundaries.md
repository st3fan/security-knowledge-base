---
type: SecurityPractice
title: "Model data flows across trust boundaries"
description: "Identify external actors, processes, stores and flows."
tags: [threat-modeling]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Threat_Modeling_Cheat_Sheet.md"
    title: "OWASP — Threat Modeling Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Model data flows across trust boundaries

## When it applies

A design may omit paths where data changes ownership or trust.

## What to check

Identify external actors, processes, stores and flows. Mark each trust boundary and
validate the model with implementers.
