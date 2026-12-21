---
type: SecurityPractice
title: "Bound expanded upload size"
description: "Enforce limits while unpacking and stop before cumulative extracted size exceeds the budget."
tags: [file-handling, resource-limits]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/File_Upload_Cheat_Sheet.md"
    title: "OWASP — File Upload Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Bound expanded upload size

## When it applies

A small compressed input can exceed disk or memory budgets.

## What to check

Enforce limits while unpacking and stop before cumulative extracted size exceeds the
budget.
