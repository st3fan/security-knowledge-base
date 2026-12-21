---
type: SecurityPractice
title: "Restrict HTTP methods per endpoint"
description: "Allow only required verbs and verify unsupported ones return method-not-allowed without side effects."
tags: [api, web]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/REST_Security_Cheat_Sheet.md"
    title: "OWASP — REST Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Webhook_Security_Cheat_Sheet.md"
    title: "OWASP — Webhook Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Restrict HTTP methods per endpoint

## When it applies

An alternate method may reach an unintended handler.

## What to check

Allow only required verbs and verify unsupported ones return method-not-allowed
without side effects.
