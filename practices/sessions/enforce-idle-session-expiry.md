---
type: SecurityPractice
title: "Enforce idle session expiry"
description: "Advance server time past the inactivity limit and verify replay of the old cookie fails."
tags: [sessions, web]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Session_Management_Cheat_Sheet.md"
    title: "OWASP — Session Management Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Enforce idle session expiry

## When it applies

An abandoned session may remain usable indefinitely.

## What to check

Advance server time past the inactivity limit and verify replay of the old cookie
fails.
