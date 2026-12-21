---
type: SecurityPractice
title: "Screen the operator behind an agent"
description: "Trace the agent to its controlling entity and verify a screening decision exists for that operator."
tags: [agents, payments]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/AML_Sanctions_AI_Agent_Payments_Cheat_Sheet.md"
    title: "OWASP — AML and Sanctions Compliance for AI Agent Payments Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Screen the operator behind an agent

## When it applies

A valid machine identity can hide an unapproved principal.

## What to check

Trace the agent to its controlling entity and verify a screening decision exists for
that operator.
