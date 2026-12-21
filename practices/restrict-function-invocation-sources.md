---
type: SecurityPractice
title: "Restrict function invocation sources"
description: "Verify allowed principals and event sources at the invocation boundary."
tags: [serverless, cloud, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Serverless_FaaS_Security_Cheat_Sheet.md"
    title: "OWASP — Serverless / FaaS Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Restrict function invocation sources

## When it applies

A public trigger may bypass intended upstream checks.

## What to check

Verify allowed principals and event sources at the invocation boundary. Test an
unauthorized direct invocation.
