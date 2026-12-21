---
type: SecurityPractice
title: "Deny on authorization service errors"
description: "Simulate timeouts and unusable responses."
tags: [authorization, error-handling]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Authorization_Decisions_And_Output_Handling_Cheat_Sheet.md"
    title: "OWASP — Authorization Decisions and Output Handling Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Authorization_Patterns_Cheat_Sheet.md"
    title: "OWASP — Authorization Patterns Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Deny on authorization service errors

## When it applies

An unavailable policy service can leave operations unguarded.

## What to check

Simulate timeouts and unusable responses. Ensure protected work stops without a
valid permit.
