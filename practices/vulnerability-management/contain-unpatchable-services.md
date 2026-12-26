---
type: SecurityPractice
title: "Contain unpatchable services"
description: "Review isolation and compensating controls against affected entry points."
tags: [vulnerability-management, networking]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Legacy_Application_Management_Cheat_Sheet.md"
    title: "OWASP — Legacy Application Management Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Contain unpatchable services

## When it applies

A known defect may remain reachable until replacement.

## What to check

Review isolation and compensating controls against affected entry points. Track
retirement with an accountable owner.
