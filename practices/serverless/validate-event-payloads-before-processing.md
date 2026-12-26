---
type: SecurityPractice
title: "Validate event payloads before processing"
description: "Check event schemas, types and allowed operations before applying business logic."
tags: [serverless, cloud, input-validation]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Serverless_FaaS_Security_Cheat_Sheet.md"
    title: "OWASP — Serverless / FaaS Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Validate event payloads before processing

## When it applies

An internal queue can deliver malformed external values.

## What to check

Check event schemas, types and allowed operations before applying business logic.
