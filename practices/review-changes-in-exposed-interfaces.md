---
type: SecurityPractice
title: "Review changes in exposed interfaces"
description: "Compare the exposed interface inventory before and after each release and investigate unexpected additions."
tags: [threat-modeling]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Attack_Surface_Analysis_Cheat_Sheet.md"
    title: "OWASP — Attack Surface Analysis Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Threat_Modeling_Cheat_Sheet.md"
    title: "OWASP — Threat Modeling Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Review changes in exposed interfaces

## When it applies

Deployment changes can introduce new trust boundaries.

## What to check

Compare the exposed interface inventory before and after each release and
investigate unexpected additions.
