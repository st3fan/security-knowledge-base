---
type: SecurityPractice
title: "Clear request state between warm invocations"
description: "Run successive requests under different identities and verify global variables and temporary files retain no caller-specific state."
tags: [serverless, cloud, privacy]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Serverless_FaaS_Security_Cheat_Sheet.md"
    title: "OWASP — Serverless / FaaS Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Clear request state between warm invocations

## When it applies

Reused runtimes can leak data across callers.

## What to check

Run successive requests under different identities and verify global variables and
temporary files retain no caller-specific state.
