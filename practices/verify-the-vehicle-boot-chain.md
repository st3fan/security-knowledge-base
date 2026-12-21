---
type: SecurityPractice
title: "Verify the vehicle boot chain"
description: "Trace startup verification from a protected root through every executable stage including recovery."
tags: [automotive, embedded]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Automotive_Security_Cheat_Sheet.md"
    title: "OWASP — Automotive Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Verify the vehicle boot chain

## When it applies

A modified recovery image can bypass checks on normal firmware.

## What to check

Trace startup verification from a protected root through every executable stage
including recovery.
