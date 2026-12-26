---
type: SecurityPractice
title: "Limit automated inventory holds"
description: "Check hold expiry and per-customer reservation limits under concurrent requests."
tags: [bot-management, business-logic]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Bot_Management_and_Anti-Automation_Cheat_Sheet.md"
    title: "OWASP — Bot Management and Anti-Automation Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Limit automated inventory holds

## When it applies

Repeated reservations can exhaust a scarce product without purchase.

## What to check

Check hold expiry and per-customer reservation limits under concurrent requests.
