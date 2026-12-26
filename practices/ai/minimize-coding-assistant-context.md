---
type: SecurityPractice
title: "Minimize coding assistant context"
description: "Inspect included files and tool results before submission."
tags: [ai, code-review, privacy]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.md"
    title: "OWASP — Secure Coding with AI Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Minimize coding assistant context

## When it applies

Automatic context collection can disclose secrets and restricted source material.

## What to check

Inspect included files and tool results before submission. Exclude unnecessary
private content from the model context.
