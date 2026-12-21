---
type: SecurityPractice
title: "Audit secret retrieval without recording values"
description: "Check access events identify the principal, secret reference, time and outcome without disclosing plaintext."
tags: [secrets, logging]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Secrets_Management_Cheat_Sheet.md"
    title: "OWASP — Secrets Management Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Audit secret retrieval without recording values

## When it applies

Unusual credential use may be invisible during an incident.

## What to check

Check access events identify the principal, secret reference, time and outcome
without disclosing plaintext.
