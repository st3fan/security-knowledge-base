---
type: SecurityPractice
title: "Restrict subprocess authority"
description: "Check the executing identity has only the permissions necessary for the external operation."
tags: [injection, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/OS_Command_Injection_Defense_Cheat_Sheet.md"
    title: "OWASP — OS Command Injection Defense Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Restrict subprocess authority

## When it applies

Child programs may inherit privileged application rights.

## What to check

Check the executing identity has only the permissions necessary for the external
operation.
