---
type: SecurityPractice
title: "Protect database snapshots"
description: "Compare snapshot encryption and restore permissions with the production data policy."
tags: [nosql, data-storage, privacy]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/NoSQL_Security_Cheat_Sheet.md"
    title: "OWASP — NoSQL Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Protect database snapshots

## When it applies

Backup copies can expose data outside database access controls.

## What to check

Compare snapshot encryption and restore permissions with the production data policy.
