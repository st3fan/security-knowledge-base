---
type: SecurityPractice
title: "Log access denials with resource context"
description: "Verify denied operations record the relevant principal and target identifiers without sensitive content."
tags: [logging, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Logging_Vocabulary_Cheat_Sheet.md"
    title: "OWASP — Application Logging Vocabulary Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Log access denials with resource context

## When it applies

A generic denial cannot identify which access rule failed.

## What to check

Verify denied operations record the relevant principal and target identifiers
without sensitive content.
