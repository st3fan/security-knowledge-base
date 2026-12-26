---
type: SecurityPractice
title: "Deny access without a matching grant"
description: "Test a new route and an unknown role without grants."
tags: [authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Authorization_Cheat_Sheet.md"
    x-redirects:
      - "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Access_Control_Cheat_Sheet.md"
    title: "OWASP — Authorization Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Django_REST_Framework_Cheat_Sheet.md"
    title: "OWASP — Django REST Framework (DRF) Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Secure_Application_Development_Cheat_Sheet.md"
    title: "OWASP — Secure Application Development Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Deny access without a matching grant

## When it applies

Unmatched resources can inherit permissive framework defaults.

## What to check

Test a new route and an unknown role without grants. Confirm the default decision
denies access.
