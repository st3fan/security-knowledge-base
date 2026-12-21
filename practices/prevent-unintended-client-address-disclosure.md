---
type: SecurityPractice
title: "Prevent unintended client address disclosure"
description: "Inspect pages and communication features for external connections that reveal client addresses."
tags: [privacy]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/User_Privacy_Protection_Cheat_Sheet.md"
    title: "OWASP — User Privacy Protection Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Prevent unintended client address disclosure

## When it applies

Direct third-party resource requests can expose a user’s network location.

## What to check

Inspect pages and communication features for external connections that reveal client
addresses.
