---
type: SecurityPractice
title: "Isolate administrative API endpoints"
description: "Inspect ingress rules and confirm administrative operations require restricted access even when paths are known."
tags: [api, web, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/REST_Security_Cheat_Sheet.md"
    title: "OWASP — REST Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Isolate administrative API endpoints

## When it applies

Public routing may expose management functions.

## What to check

Inspect ingress rules and confirm administrative operations require restricted
access even when paths are known.
