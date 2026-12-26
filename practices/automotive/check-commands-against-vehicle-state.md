---
type: SecurityPractice
title: "Check commands against vehicle state"
description: "Test that the handler rejects operations outside the permitted operating state."
tags: [automotive, embedded, input-validation]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Automotive_Security_Cheat_Sheet.md"
    title: "OWASP — Automotive Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Check commands against vehicle state

## When it applies

A valid command may be unsafe while moving.

## What to check

Test that the handler rejects operations outside the permitted operating state.
