---
type: SecurityPractice
title: "Check token revocation before access"
description: "Where immediate invalidation is needed, check current status or a denylist until token expiry."
tags: [jwt, authentication, sessions]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/JSON_Web_Token_Cheat_Sheet.md"
    title: "OWASP — JSON Web Token Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Check token revocation before access

## When it applies

A signed token may remain valid after logout.

## What to check

Where immediate invalidation is needed, check current status or a denylist until
token expiry.
