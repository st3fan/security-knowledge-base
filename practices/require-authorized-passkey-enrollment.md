---
type: SecurityPractice
title: "Require authorized passkey enrollment"
description: "Bind registration options to an authorized account context and require fresh proof for credential additions."
tags: [passkeys, authentication]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Passkey_Security_Cheat_Sheet.md"
    title: "OWASP — Passkey Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Require authorized passkey enrollment

## When it applies

An unattended session can register another person’s authenticator.

## What to check

Bind registration options to an authorized account context and require fresh proof
for credential additions.
