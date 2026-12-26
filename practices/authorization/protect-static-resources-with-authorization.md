---
type: SecurityPractice
title: "Protect static resources with authorization"
description: "Request a protected file without its required grant and verify every serving layer denies access."
tags: [authorization, file-handling]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Authorization_Cheat_Sheet.md"
    x-redirects:
      - "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Access_Control_Cheat_Sheet.md"
    title: "OWASP — Authorization Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Protect static resources with authorization

## When it applies

Direct file URLs can escape application checks.

## What to check

Request a protected file without its required grant and verify every serving layer
denies access.
