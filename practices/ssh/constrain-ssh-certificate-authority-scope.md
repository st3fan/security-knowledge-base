---
type: SecurityPractice
title: "Constrain SSH certificate authority scope"
description: "Inspect accepted principals and validity intervals and verify host and user trust are appropriately separated."
tags: [ssh, infrastructure]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/SSH_Security_Cheat_Sheet.md"
    title: "OWASP — SSH Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Constrain SSH certificate authority scope

## When it applies

A trusted authority may issue credentials for unintended identities.

## What to check

Inspect accepted principals and validity intervals and verify host and user trust
are appropriately separated.
