---
type: SecurityPractice
title: "Limit one-time code guesses"
description: "Check attempt limits and expiry remain effective when a user requests replacement codes."
tags: [authentication, mfa, resource-limits]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Multifactor_Authentication_Cheat_Sheet.md"
    title: "OWASP — Multifactor Authentication Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Limit one-time code guesses

## When it applies

Short codes can be guessed through repeated requests.

## What to check

Check attempt limits and expiry remain effective when a user requests replacement
codes.
