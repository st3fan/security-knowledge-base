---
type: SecurityPractice
title: "Keep production PHP errors off responses"
description: "Check effective production settings disable error display and direct diagnostics to a protected log."
tags: [php, configuration, error-handling]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/PHP_Configuration_Cheat_Sheet.md"
    title: "OWASP — PHP Configuration Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Keep production PHP errors off responses

## When it applies

Runtime warnings can reveal filesystem and configuration details.

## What to check

Check effective production settings disable error display and direct diagnostics to
a protected log.
