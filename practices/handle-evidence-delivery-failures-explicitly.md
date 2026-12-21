---
type: SecurityPractice
title: "Handle evidence delivery failures explicitly"
description: "Test interrupted recording and delivery."
tags: [agents, logging, error-handling]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.md"
    title: "OWASP — Verifying Third-Party Agent Execution Evidence Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Handle evidence delivery failures explicitly

## When it applies

Missing records can be mistaken for successful verification.

## What to check

Test interrupted recording and delivery. Verify missing evidence prevents an
unsupported success decision.
