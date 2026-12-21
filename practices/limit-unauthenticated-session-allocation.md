---
type: SecurityPractice
title: "Limit unauthenticated session allocation"
description: "Identify when sessions are allocated and verify idle entries expire under load."
tags: [resource-limits, sessions]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Denial_of_Service_Cheat_Sheet.md"
    title: "OWASP — Denial of Service Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Limit unauthenticated session allocation

## When it applies

Anonymous requests can grow server-side session storage.

## What to check

Identify when sessions are allocated and verify idle entries expire under load.
