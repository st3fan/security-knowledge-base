---
type: SecurityPractice
title: "Require encrypted socket connections"
description: "Verify production clients and proxies use secure WebSocket transport and reject insecure upgrades."
tags: [websockets, web, tls]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/WebSocket_Security_Cheat_Sheet.md"
    title: "OWASP — WebSocket Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Require encrypted socket connections

## When it applies

Plain browser socket traffic can disclose session data.

## What to check

Verify production clients and proxies use secure WebSocket transport and reject
insecure upgrades.
