---
type: SecurityPractice
title: "Block compromised passwords"
description: "Check proposed passwords against a compromised-password list at enrollment and password change."
tags: [authentication]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Authentication_Cheat_Sheet.md"
    title: "OWASP — Authentication Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Credential_Stuffing_Prevention_Cheat_Sheet.md"
    title: "OWASP — Credential Stuffing Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Block compromised passwords

## When it applies

A password may satisfy complexity rules despite being widely known.

## What to check

Check proposed passwords against a compromised-password list at enrollment and
password change.
