---
type: SecurityPractice
title: "Verify flight firmware before loading"
description: "Check firmware signature verification and test rejection of an altered image."
tags: [embedded, supply-chain]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Drone_Security_Cheat_Sheet.md"
    title: "OWASP — Drone Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Verify flight firmware before loading

## When it applies

Unverified updates can replace control software.

## What to check

Check firmware signature verification and test rejection of an altered image.
