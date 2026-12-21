---
type: SecurityPractice
title: "Review persistent assistant instructions"
description: "Inspect instruction and configuration diffs for new permissions or directives unrelated to the requested task."
tags: [ai, code-review, agents]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.md"
    title: "OWASP — Secure Coding with AI Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Review persistent assistant instructions

## When it applies

Changes to repository guidance can steer later automated work.

## What to check

Inspect instruction and configuration diffs for new permissions or directives
unrelated to the requested task.
