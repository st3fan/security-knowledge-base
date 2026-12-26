---
type: SecurityPractice
title: "Narrow the relying party scope"
description: "Verify the selected domain covers only intended origins and check complete origins against the configured allowlist."
tags: [passkeys, authentication]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Passkey_Security_Cheat_Sheet.md"
    title: "OWASP — Passkey Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Narrow the relying party scope

## When it applies

A broad relying party identifier can include unrelated sites.

## What to check

Verify the selected domain covers only intended origins and check complete origins
against the configured allowlist.
