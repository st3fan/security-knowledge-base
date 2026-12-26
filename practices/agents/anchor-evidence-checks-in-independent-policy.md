---
type: SecurityPractice
title: "Anchor evidence checks in independent policy"
description: "Load expected signer and artifact requirements from trusted reviewer configuration and reject mismatches with the submitted evidence."
tags: [agents, logging]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.md"
    title: "OWASP — Verifying Third-Party Agent Execution Evidence Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Anchor evidence checks in independent policy

## When it applies

A supplier-controlled record can set its own acceptance criteria.

## What to check

Load expected signer and artifact requirements from trusted reviewer configuration
and reject mismatches with the submitted evidence.
