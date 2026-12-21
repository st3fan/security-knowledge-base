---
type: SecurityPractice
title: "Automate secret rotation"
description: "Observe a rotation cycle through issuance, consumer refresh and retirement of the old value."
tags: [secrets]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Secrets_Management_Cheat_Sheet.md"
    title: "OWASP — Secrets Management Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Serverless_FaaS_Security_Cheat_Sheet.md"
    title: "OWASP — Serverless / FaaS Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Automate secret rotation

## When it applies

Manual replacement can leave stale copies in active use.

## What to check

Observe a rotation cycle through issuance, consumer refresh and retirement of the
old value.
