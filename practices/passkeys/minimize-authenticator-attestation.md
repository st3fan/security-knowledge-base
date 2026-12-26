---
type: SecurityPractice
title: "Minimize authenticator attestation"
description: "Request identifying attestation only when the relying party actually needs verified device properties."
tags: [passkeys, authentication, privacy]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Passkey_Security_Cheat_Sheet.md"
    title: "OWASP — Passkey Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Minimize authenticator attestation

## When it applies

Device evidence can unnecessarily identify users.

## What to check

Request identifying attestation only when the relying party actually needs verified
device properties.
