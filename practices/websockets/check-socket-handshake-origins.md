---
type: SecurityPractice
title: "Check socket handshake origins"
description: "Compare browser origins with a strict allowlist before accepting the upgrade."
tags: [websockets, web, csrf]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/WebSocket_Security_Cheat_Sheet.md"
    title: "OWASP — WebSocket Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Check socket handshake origins

## When it applies

Cookies can authenticate a connection initiated by another site.

## What to check

Compare browser origins with a strict allowlist before accepting the upgrade.
