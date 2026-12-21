---
type: SecurityPractice
title: "End socket access when sessions expire"
description: "Invalidate the session while connected and verify privileged messages stop immediately."
tags: [websockets, web, sessions]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/WebSocket_Security_Cheat_Sheet.md"
    title: "OWASP — WebSocket Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# End socket access when sessions expire

## When it applies

Long-lived connections can outlast authorization.

## What to check

Invalidate the session while connected and verify privileged messages stop
immediately.
