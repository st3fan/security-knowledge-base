---
type: SecurityPractice
title: "Expire retained log copies"
description: "Compare deletion schedules across active logs, exports and archived copies."
tags: [logging, privacy]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Logging_Cheat_Sheet.md"
    title: "OWASP — Logging Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Expire retained log copies

## When it applies

Backups can preserve personal information past its intended lifetime.

## What to check

Compare deletion schedules across active logs, exports and archived copies.
