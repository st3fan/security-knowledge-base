---
type: SecurityPractice
title: "Log build credential access"
description: "Match secret access events to job identity and purpose without recording secret values."
tags: [cicd, logging, secrets]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/CI_CD_Security_Cheat_Sheet.md"
    title: "OWASP — CI/CD Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Log build credential access

## When it applies

A compromised pipeline may retrieve credentials outside a release.

## What to check

Match secret access events to job identity and purpose without recording secret
values.
