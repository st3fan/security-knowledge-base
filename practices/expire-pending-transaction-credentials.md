---
type: SecurityPractice
title: "Expire pending transaction credentials"
description: "Check the server rejects authorization evidence presented after its short validity window."
tags: [authorization, business-logic]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Transaction_Authorization_Cheat_Sheet.md"
    title: "OWASP — Transaction Authorization Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Expire pending transaction credentials

## When it applies

A previously issued approval code may remain usable too long.

## What to check

Check the server rejects authorization evidence presented after its short validity
window.
