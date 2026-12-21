---
type: SecurityPractice
title: "Distinguish event time from receipt time"
description: "Identify the clock and trust source for each timestamp and limit conclusions to the ordering actually supported."
tags: [agents, logging]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.md"
    title: "OWASP — Verifying Third-Party Agent Execution Evidence Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Distinguish event time from receipt time

## When it applies

A receiving timestamp alone cannot establish when an action occurred.

## What to check

Identify the clock and trust source for each timestamp and limit conclusions to the
ordering actually supported.
