---
type: SecurityPractice
title: "Verify payment agent identity before screening"
description: "Check the agent’s verified credentials before accepting its screening request."
tags: [agents, payments, authentication]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/AML_Sanctions_AI_Agent_Payments_Cheat_Sheet.md"
    title: "OWASP — AML and Sanctions Compliance for AI Agent Payments Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Verify payment agent identity before screening

## When it applies

Self-asserted identity can misdirect a screening decision.

## What to check

Check the agent’s verified credentials before accepting its screening request.
