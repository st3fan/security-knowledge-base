---
type: SecurityPractice
title: "Keep credentials out of request URLs"
description: "Inspect clients and API examples for credentials in paths or query parameters."
tags: [api, web, secrets]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/REST_Security_Cheat_Sheet.md"
    title: "OWASP — REST Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Keep credentials out of request URLs

## When it applies

URLs are frequently copied to logs and history.

## What to check

Inspect clients and API examples for credentials in paths or query parameters. Use
protected headers or bodies.
