---
type: SecurityPractice
title: "Revoke residual access after compromise recovery"
description: "After verified compromise recovery try previous sessions and unused reset links."
tags: [authentication, sessions]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Forgot_Password_Cheat_Sheet.md"
    title: "OWASP — Forgot Password Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Revoke residual access after compromise recovery

## When it applies

Old sessions and outstanding recovery links can preserve unauthorized access.

## What to check

After verified compromise recovery try previous sessions and unused reset links.
Confirm all have been invalidated.
