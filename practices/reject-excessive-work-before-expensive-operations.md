---
type: SecurityPractice
title: "Reject excessive work before expensive operations"
description: "Check low-cost validation and applicable access checks occur before costly queries or processing."
tags: [resource-limits]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Denial_of_Service_Cheat_Sheet.md"
    title: "OWASP — Denial of Service Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Reject excessive work before expensive operations

## When it applies

Large unauthenticated requests can consume database or compute capacity.

## What to check

Check low-cost validation and applicable access checks occur before costly queries
or processing.
