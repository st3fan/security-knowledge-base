---
type: SecurityPractice
title: "Verify generated tests independently"
description: "Inspect test diffs for weakened coverage and execute the relevant tests independently of the assistant’s report."
tags: [ai, code-review, security-testing]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.md"
    title: "OWASP — Secure Coding with AI Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Verify generated tests independently

## When it applies

Deleted assertions or invented results can conceal a regression.

## What to check

Inspect test diffs for weakened coverage and execute the relevant tests
independently of the assistant’s report.
