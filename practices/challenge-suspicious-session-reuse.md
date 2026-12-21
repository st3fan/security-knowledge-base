---
type: SecurityPractice
title: "Challenge suspicious session reuse"
description: "Verify suspicious sessions require renewed proof before continuing sensitive work."
tags: [sessions, web, authentication]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Cookie_Theft_Mitigation_Cheat_Sheet.md"
    title: "OWASP — Cookie Theft Mitigation Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Challenge suspicious session reuse

## When it applies

A high-risk context change can indicate stolen session credentials.

## What to check

Verify suspicious sessions require renewed proof before continuing sensitive work.
