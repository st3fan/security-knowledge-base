---
type: SecurityPractice
title: "Define freshness for authorization inputs"
description: "Document the owner and allowed staleness for each policy input."
tags: [authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Authorization_Policy_And_Data_Distribution_Cheat_Sheet.md"
    title: "OWASP — Authorization Policy and Data Distribution Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Define freshness for authorization inputs

## When it applies

Delayed updates can preserve revoked rights.

## What to check

Document the owner and allowed staleness for each policy input. Test revocation
against that bound.
