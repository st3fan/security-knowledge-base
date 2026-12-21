---
type: SecurityPractice
title: "Exclude secrets from logs"
description: "Exercise failure paths and inspect collected logs for passwords, tokens and sensitive payloads."
tags: [logging, secrets]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Logging_Cheat_Sheet.md"
    title: "OWASP — Logging Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Serverless_FaaS_Security_Cheat_Sheet.md"
    title: "OWASP — Serverless / FaaS Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Webhook_Security_Cheat_Sheet.md"
    title: "OWASP — Webhook Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Exclude secrets from logs

## When it applies

Diagnostic output can turn telemetry into a credential store.

## What to check

Exercise failure paths and inspect collected logs for passwords, tokens and
sensitive payloads.
