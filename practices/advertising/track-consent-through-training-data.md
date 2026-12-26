---
type: SecurityPractice
title: "Track consent through training data"
description: "Trace training rows and retrieved chunks to their origin and permitted purpose."
tags: [advertising, ai, privacy]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/AI-Powered_Advertising_Systems_Security_Cheat_Sheet.md"
    title: "OWASP — AI-Powered Advertising Systems Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Track consent through training data

## When it applies

Consent withdrawal can leave personal data in model inputs.

## What to check

Trace training rows and retrieved chunks to their origin and permitted purpose.
Verify a withdrawal excludes affected records from future use.
