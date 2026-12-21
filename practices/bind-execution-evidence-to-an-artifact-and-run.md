---
type: SecurityPractice
title: "Bind execution evidence to an artifact and run"
description: "Compare the recorded artifact digest and execution identifier with the expected job and inputs."
tags: [agents, logging, supply-chain]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.md"
    title: "OWASP — Verifying Third-Party Agent Execution Evidence Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Bind execution evidence to an artifact and run

## When it applies

Evidence for one revision may be presented for another.

## What to check

Compare the recorded artifact digest and execution identifier with the expected job
and inputs.
