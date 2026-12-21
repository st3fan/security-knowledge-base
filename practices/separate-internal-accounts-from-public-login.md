---
type: SecurityPractice
title: "Separate internal accounts from public login"
description: "Verify service and administrative backend accounts cannot authenticate through customer-facing routes."
tags: [authentication]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Authentication_Cheat_Sheet.md"
    title: "OWASP — Authentication Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Separate internal accounts from public login

## When it applies

Public login flows can expose privileged infrastructure identities.

## What to check

Verify service and administrative backend accounts cannot authenticate through
customer-facing routes.
