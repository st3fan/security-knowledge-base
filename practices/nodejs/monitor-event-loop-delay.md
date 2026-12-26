---
type: SecurityPractice
title: "Monitor event loop delay"
description: "Confirm sustained processing delays trigger observable metrics or alerts under representative load."
tags: [nodejs, javascript, resource-limits]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Nodejs_Security_Cheat_Sheet.md"
    title: "OWASP — NodeJS Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Monitor event loop delay

## When it applies

A busy event loop can hide application overload.

## What to check

Confirm sustained processing delays trigger observable metrics or alerts under
representative load.
