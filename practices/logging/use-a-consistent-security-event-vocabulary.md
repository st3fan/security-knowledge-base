---
type: SecurityPractice
title: "Use a consistent security event vocabulary"
description: "Check producers use stable identifiers and documented fields for equivalent security events."
tags: [logging]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Logging_Vocabulary_Cheat_Sheet.md"
    title: "OWASP — Application Logging Vocabulary Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Use a consistent security event vocabulary

## When it applies

Different event names can prevent correlation across applications.

## What to check

Check producers use stable identifiers and documented fields for equivalent security
events.
