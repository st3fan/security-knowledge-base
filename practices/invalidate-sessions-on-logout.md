---
type: SecurityPractice
title: "Invalidate sessions on logout"
description: "Replay the previous identifier after sign-out and verify the server refuses it."
tags: [sessions, web]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Session_Management_Cheat_Sheet.md"
    title: "OWASP — Session Management Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Invalidate sessions on logout

## When it applies

Clearing the browser cookie alone leaves a reusable server session.

## What to check

Replay the previous identifier after sign-out and verify the server refuses it.
