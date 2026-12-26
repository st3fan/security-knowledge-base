---
type: SecurityPractice
title: "Protect refresh tokens against replay"
description: "Verify sender binding or rotation with reuse detection."
tags: [oauth, authentication]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/OAuth2_Cheat_Sheet.md"
    title: "OWASP — OAuth 2.0 Protocol Cheatsheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Protect refresh tokens against replay

## When it applies

A copied refresh token can provide continuing access.

## What to check

Verify sender binding or rotation with reuse detection. Confirm a replaced token
cannot mint new credentials.
