---
type: SecurityPractice
title: "Maintain a machine-readable authorization matrix"
description: "Map roles, operations and relevant data scope to expected outcomes."
tags: [authorization, security-testing]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Authorization_Regression_Testing_Cheat_Sheet.md"
    title: "OWASP — Authorization Regression Testing Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Authorization_Testing_Automation_Cheat_Sheet.md"
    title: "OWASP — Authorization Testing Automation Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Maintain a machine-readable authorization matrix

## When it applies

Unwritten access assumptions drift as endpoints change.

## What to check

Map roles, operations and relevant data scope to expected outcomes. Compare the
matrix with the current API contract.
