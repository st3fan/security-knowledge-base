---
type: SecurityPractice
title: "Record token lifecycle events"
description: "Correlate token issuance, revocation and detected reuse by safe identifiers without storing bearer values."
tags: [logging, sessions]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Logging_Vocabulary_Cheat_Sheet.md"
    title: "OWASP — Application Logging Vocabulary Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Record token lifecycle events

## When it applies

Issued credentials can outlive the expected session.

## What to check

Correlate token issuance, revocation and detected reuse by safe identifiers without
storing bearer values.
