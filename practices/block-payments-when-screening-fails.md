---
type: SecurityPractice
title: "Block payments when screening fails"
description: "Simulate an unavailable screening service and confirm settlement remains blocked without an affirmative result."
tags: [agents, payments, error-handling]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/AML_Sanctions_AI_Agent_Payments_Cheat_Sheet.md"
    title: "OWASP — AML and Sanctions Compliance for AI Agent Payments Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Block payments when screening fails

## When it applies

A timeout can be mistaken for clearance.

## What to check

Simulate an unavailable screening service and confirm settlement remains blocked
without an affirmative result.
