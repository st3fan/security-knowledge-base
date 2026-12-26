---
type: SecurityPractice
title: "Reject unissued session identifiers"
description: "Submit an unknown session ID and verify the server allocates a fresh value instead of adopting it."
tags: [sessions, web]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Session_Management_Cheat_Sheet.md"
    title: "OWASP — Session Management Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Reject unissued session identifiers

## When it applies

Accepting arbitrary identifiers enables session fixation.

## What to check

Submit an unknown session ID and verify the server allocates a fresh value instead
of adopting it.
