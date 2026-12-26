---
type: SecurityPractice
title: "Monitor socket activity beyond the handshake"
description: "Verify message validation failures, authorization denials and abnormal disconnects are recorded without sensitive message contents."
tags: [websockets, logging]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/WebSocket_Security_Cheat_Sheet.md"
    title: "OWASP — WebSocket Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Monitor socket activity beyond the handshake

## When it applies

Ordinary HTTP logs may miss everything after an upgrade.

## What to check

Verify message validation failures, authorization denials and abnormal disconnects
are recorded without sensitive message contents.
