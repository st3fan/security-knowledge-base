---
type: SecurityPractice
title: "Close connections after framing errors"
description: "Test malformed requests cause connection closure and never return a contaminated connection to the pool."
tags: [web, networking, error-handling]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/HTTP_Request_Smuggling_Prevention_Cheat_Sheet.md"
    title: "OWASP — HTTP Request Smuggling Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Close connections after framing errors

## When it applies

Residual data can affect a later request on a reused connection.

## What to check

Test malformed requests cause connection closure and never return a contaminated
connection to the pool.
