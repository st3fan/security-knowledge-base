---
type: SecurityPractice
title: "Centralize exception handling"
description: "Check the global handler covers routing and application failures and records useful diagnostics internally."
tags: [error-handling, logging]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Error_Handling_Cheat_Sheet.md"
    title: "OWASP — Error Handling Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Centralize exception handling

## When it applies

Individual endpoints may leak errors outside local catch blocks.

## What to check

Check the global handler covers routing and application failures and records useful
diagnostics internally.
