---
type: SecurityPractice
title: "Protect the application signing secret"
description: "Inspect settings for securely provisioned environment-specific keys and no predictable fallback."
tags: [django, python, web, secrets]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Django_Security_Cheat_Sheet.md"
    title: "OWASP — Django Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Protect the application signing secret

## When it applies

Disclosed framework keys can compromise signed application values.

## What to check

Inspect settings for securely provisioned environment-specific keys and no
predictable fallback.
