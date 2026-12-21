---
type: SecurityPractice
title: "Display significant transaction details for approval"
description: "Compare the recipient, amount and other significant fields shown to the user with the server’s pending transaction."
tags: [authorization, business-logic, payments]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Transaction_Authorization_Cheat_Sheet.md"
    title: "OWASP — Transaction Authorization Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Display significant transaction details for approval

## When it applies

A generic confirmation may authorize a different operation than the user intended.

## What to check

Compare the recipient, amount and other significant fields shown to the user with
the server’s pending transaction.
