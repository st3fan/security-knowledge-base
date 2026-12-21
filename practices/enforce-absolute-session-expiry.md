---
type: SecurityPractice
title: "Enforce absolute session expiry"
description: "Test active sessions still require renewed authentication after the maximum lifetime."
tags: [sessions, web]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Session_Management_Cheat_Sheet.md"
    title: "OWASP — Session Management Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Enforce absolute session expiry

## When it applies

Continuous use can keep a stolen session alive.

## What to check

Test active sessions still require renewed authentication after the maximum
lifetime.
