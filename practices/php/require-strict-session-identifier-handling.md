---
type: SecurityPractice
title: "Require strict session identifier handling"
description: "Check strict mode is enabled and only cookies transport session IDs."
tags: [php, configuration, sessions]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/PHP_Configuration_Cheat_Sheet.md"
    title: "OWASP — PHP Configuration Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Require strict session identifier handling

## When it applies

A client-supplied session identifier may be accepted before login.

## What to check

Check strict mode is enabled and only cookies transport session IDs.
