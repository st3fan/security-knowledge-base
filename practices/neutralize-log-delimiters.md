---
type: SecurityPractice
title: "Neutralize log delimiters"
description: "Use structured fields and encode line breaks or delimiters."
tags: [logging, injection]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Logging_Cheat_Sheet.md"
    title: "OWASP — Logging Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Neutralize log delimiters

## When it applies

Untrusted text can create misleading extra entries.

## What to check

Use structured fields and encode line breaks or delimiters. Verify each input yields
one event.
