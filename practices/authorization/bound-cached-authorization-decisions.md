---
type: SecurityPractice
title: "Bound cached authorization decisions"
description: "Check cache keys cover subject, action, resource, tenant and relevant inputs."
tags: [authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Authorization_Decisions_And_Output_Handling_Cheat_Sheet.md"
    title: "OWASP — Authorization Decisions and Output Handling Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Authorization_Policy_And_Data_Distribution_Cheat_Sheet.md"
    title: "OWASP — Authorization Policy and Data Distribution Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Bound cached authorization decisions

## When it applies

A decision may be reused for another principal or after revocation.

## What to check

Check cache keys cover subject, action, resource, tenant and relevant inputs. Limit
lifetime to the allowed freshness window.
