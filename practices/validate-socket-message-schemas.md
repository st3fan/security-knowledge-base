---
type: SecurityPractice
title: "Validate socket message schemas"
description: "Reject unexpected message types, invalid fields and unsupported operations before dispatch."
tags: [websockets, web, input-validation]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/WebSocket_Security_Cheat_Sheet.md"
    title: "OWASP — WebSocket Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Validate socket message schemas

## When it applies

Malformed frames can reach privileged handlers.

## What to check

Reject unexpected message types, invalid fields and unsupported operations before
dispatch.
