---
type: SecurityPractice
title: "Authenticate vehicle messages with freshness"
description: "Verify message authentication and reject replayed freshness values before dispatch."
tags: [automotive, embedded, authentication]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Automotive_Security_Cheat_Sheet.md"
    title: "OWASP — Automotive Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Authenticate vehicle messages with freshness

## When it applies

The vehicle bus alone cannot establish who sent a command.

## What to check

Verify message authentication and reject replayed freshness values before dispatch.
