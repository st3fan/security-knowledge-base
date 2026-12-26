---
type: SecurityPractice
title: "Provide remote session revocation"
description: "Verify a user can terminate a remote session and that its credential stops working immediately."
tags: [privacy, sessions]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/User_Privacy_Protection_Cheat_Sheet.md"
    title: "OWASP — User Privacy Protection Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Provide remote session revocation

## When it applies

A user may lose access to a device with an active session.

## What to check

Verify a user can terminate a remote session and that its credential stops working
immediately.
