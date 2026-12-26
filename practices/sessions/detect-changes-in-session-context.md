---
type: SecurityPractice
title: "Detect changes in session context"
description: "Compare current client and network signals with the session baseline."
tags: [sessions, web]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Cookie_Theft_Mitigation_Cheat_Sheet.md"
    title: "OWASP — Cookie Theft Mitigation Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Session_Management_Cheat_Sheet.md"
    title: "OWASP — Session Management Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Detect changes in session context

## When it applies

A stolen cookie can be replayed from another client.

## What to check

Compare current client and network signals with the session baseline. Test normal
travel and browser upgrades to limit false alarms.
