---
type: SecurityPractice
title: "Combine login signals across networks"
description: "Correlate account, connection and device patterns before escalating a login challenge."
tags: [authentication, bot-management]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Credential_Stuffing_Prevention_Cheat_Sheet.md"
    title: "OWASP — Credential Stuffing Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Combine login signals across networks

## When it applies

Distributed login attempts can stay below per-address limits.

## What to check

Correlate account, connection and device patterns before escalating a login
challenge.
