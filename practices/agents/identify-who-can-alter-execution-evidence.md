---
type: SecurityPractice
title: "Identify who can alter execution evidence"
description: "Map write and modification permissions for each record and check for independent corroboration."
tags: [agents, logging]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.md"
    title: "OWASP — Verifying Third-Party Agent Execution Evidence Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Identify who can alter execution evidence

## When it applies

A record written solely by the actor under review can be misleading.

## What to check

Map write and modification permissions for each record and check for independent
corroboration.
