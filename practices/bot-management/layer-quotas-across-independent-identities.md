---
type: SecurityPractice
title: "Layer quotas across independent identities"
description: "Compare account, network and endpoint quotas."
tags: [bot-management, resource-limits]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Bot_Management_and_Anti-Automation_Cheat_Sheet.md"
    title: "OWASP — Bot Management and Anti-Automation Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Layer quotas across independent identities

## When it applies

A single per-address limit misses distributed activity.

## What to check

Compare account, network and endpoint quotas. Test bursts and sustained activity
independently.
