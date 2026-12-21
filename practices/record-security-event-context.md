---
type: SecurityPractice
title: "Record security event context"
description: "Check events include time, actor, action, affected resource, outcome and an interaction identifier."
tags: [logging]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Logging_Cheat_Sheet.md"
    title: "OWASP — Logging Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Logging_Vocabulary_Cheat_Sheet.md"
    title: "OWASP — Application Logging Vocabulary Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Record security event context

## When it applies

An isolated error string rarely identifies who did what.

## What to check

Check events include time, actor, action, affected resource, outcome and an
interaction identifier.
