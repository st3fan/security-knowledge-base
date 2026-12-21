---
type: SecurityPractice
title: "Authenticate drone control links"
description: "Require an authenticated controller and reject messages without valid integrity evidence."
tags: [embedded, authentication]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Drone_Security_Cheat_Sheet.md"
    title: "OWASP — Drone Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Authenticate drone control links

## When it applies

Unverified radio messages can alter flight behavior.

## What to check

Require an authenticated controller and reject messages without valid integrity
evidence.
