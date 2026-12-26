---
type: SecurityPractice
title: "Limit agent execution budgets"
description: "Test that tool calls stop at the configured cost, time or iteration limit."
tags: [ai, agents, resource-limits]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/AI_Agent_Security_Cheat_Sheet.md"
    title: "OWASP — AI Agent Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Limit agent execution budgets

## When it applies

Recursive planning can exhaust money or compute.

## What to check

Test that tool calls stop at the configured cost, time or iteration limit.
