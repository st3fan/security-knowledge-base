---
type: SecurityPractice
title: "Detect incomplete execution records"
description: "Reconcile recorded steps with an independent expected sequence and treat unexplained gaps as incomplete evidence."
tags: [agents, logging]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.md"
    title: "OWASP — Verifying Third-Party Agent Execution Evidence Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Detect incomplete execution records

## When it applies

Individually valid events can conceal omissions.

## What to check

Reconcile recorded steps with an independent expected sequence and treat unexplained
gaps as incomplete evidence.
