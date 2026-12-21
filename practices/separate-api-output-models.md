---
type: SecurityPractice
title: "Separate API output models"
description: "Review response model declarations and assert secret fields never appear in serialized output."
tags: [fastapi, python, api, privacy]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/FastAPI_Security_Cheat_Sheet.md"
    title: "OWASP — FastAPI Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Separate API output models

## When it applies

Returning persistence objects can disclose internal attributes.

## What to check

Review response model declarations and assert secret fields never appear in
serialized output.
