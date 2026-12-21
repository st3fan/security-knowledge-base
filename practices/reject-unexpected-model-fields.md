---
type: SecurityPractice
title: "Reject unexpected model fields"
description: "Check request models forbid extras and reject client-supplied administrative properties."
tags: [fastapi, python, api, input-validation]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/FastAPI_Security_Cheat_Sheet.md"
    title: "OWASP — FastAPI Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Reject unexpected model fields

## When it applies

Ignored or forwarded keys can hide unauthorized updates.

## What to check

Check request models forbid extras and reject client-supplied administrative
properties.
