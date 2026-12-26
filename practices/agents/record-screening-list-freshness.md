---
type: SecurityPractice
title: "Record screening list freshness"
description: "Check the signed receipt identifies the list version or timestamp and that stale evidence fails the freshness policy."
tags: [agents, payments]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/AML_Sanctions_AI_Agent_Payments_Cheat_Sheet.md"
    title: "OWASP — AML and Sanctions Compliance for AI Agent Payments Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Record screening list freshness

## When it applies

An old clearance may outlive the data used to produce it.

## What to check

Check the signed receipt identifies the list version or timestamp and that stale
evidence fails the freshness policy.
