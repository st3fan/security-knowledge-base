---
type: SecurityPractice
title: "Authorize each socket message"
description: "Check the current principal’s rights for each requested operation and resource."
tags: [websockets, web, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/WebSocket_Security_Cheat_Sheet.md"
    title: "OWASP — WebSocket Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Authorize each socket message

## When it applies

Permission to connect does not cover every command.

## What to check

Check the current principal’s rights for each requested operation and resource.
