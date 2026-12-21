---
type: SecurityPractice
title: "Treat authenticator counters as risk signals"
description: "Review handling of non-increasing counters against authenticator capabilities."
tags: [passkeys, authentication]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Passkey_Security_Cheat_Sheet.md"
    title: "OWASP — Passkey Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Treat authenticator counters as risk signals

## When it applies

Synced credentials may have inconsistent or absent signature counters.

## What to check

Review handling of non-increasing counters against authenticator capabilities. Avoid
unconditional lockout based on counters alone.
