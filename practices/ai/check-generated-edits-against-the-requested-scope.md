---
type: SecurityPractice
title: "Check generated edits against the requested scope"
description: "Compare every modified file with the accepted task and investigate unexpected authorization or configuration changes."
tags: [ai, code-review]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.md"
    title: "OWASP — Secure Coding with AI Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Check generated edits against the requested scope

## When it applies

A plausible summary can hide unrelated changes.

## What to check

Compare every modified file with the accepted task and investigate unexpected
authorization or configuration changes.
