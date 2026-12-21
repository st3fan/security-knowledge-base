---
type: SecurityPractice
title: "Check navigation sensor consistency"
description: "Compare independent sensor readings and verify safe behavior on implausible disagreement."
tags: [embedded, input-validation]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Drone_Security_Cheat_Sheet.md"
    title: "OWASP — Drone Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Check navigation sensor consistency

## When it applies

False readings can cause unsafe flight decisions.

## What to check

Compare independent sensor readings and verify safe behavior on implausible
disagreement.
