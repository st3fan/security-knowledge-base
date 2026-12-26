---
type: SecurityPractice
title: "Validate passkey responses on the server"
description: "Trace response handling through a maintained verifier checking challenge, origin, relying party, signature and required flags."
tags: [passkeys, authentication]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Passkey_Security_Cheat_Sheet.md"
    title: "OWASP — Passkey Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Validate passkey responses on the server

## When it applies

Browser success alone does not prove possession to the server.

## What to check

Trace response handling through a maintained verifier checking challenge, origin,
relying party, signature and required flags.
