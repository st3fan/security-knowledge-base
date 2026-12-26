---
type: SecurityPractice
title: "Separate evidence verification from issuance"
description: "Verify reviewers can authenticate records without obtaining authority to create valid ones."
tags: [agents, logging, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.md"
    title: "OWASP — Verifying Third-Party Agent Execution Evidence Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Separate evidence verification from issuance

## When it applies

A reviewer with signing capabilities may fabricate the evidence being checked.

## What to check

Verify reviewers can authenticate records without obtaining authority to create
valid ones.
