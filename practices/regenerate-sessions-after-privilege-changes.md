---
type: SecurityPractice
title: "Regenerate sessions after privilege changes"
description: "Test login and elevation issue new identifiers and invalidate previous ones."
tags: [sessions, web, authentication]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Session_Management_Cheat_Sheet.md"
    title: "OWASP — Session Management Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Regenerate sessions after privilege changes

## When it applies

A pre-login identifier could become a privileged credential.

## What to check

Test login and elevation issue new identifiers and invalidate previous ones.
