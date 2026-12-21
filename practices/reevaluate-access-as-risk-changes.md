---
type: SecurityPractice
title: "Reevaluate access as risk changes"
description: "Test that changes in posture or session risk trigger a new decision and can revoke access."
tags: [zero-trust, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Zero_Trust_Architecture_Cheat_Sheet.md"
    title: "OWASP — Zero Trust Architecture Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Reevaluate access as risk changes

## When it applies

A previously valid session may continue after device or identity compromise.

## What to check

Test that changes in posture or session risk trigger a new decision and can revoke
access.
