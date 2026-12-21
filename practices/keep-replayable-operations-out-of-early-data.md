---
type: SecurityPractice
title: "Keep replayable operations out of early data"
description: "Disable early data for state-changing operations and verify repeated early requests cannot cause duplicate effects."
tags: [tls, transport-security]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Transport_Layer_Security_Cheat_Sheet.md"
    x-redirects:
      - "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Transport_Layer_Protection_Cheat_Sheet.md"
    title: "OWASP — Transport Layer Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Keep replayable operations out of early data

## When it applies

TLS early data can be replayed.

## What to check

Disable early data for state-changing operations and verify repeated early requests
cannot cause duplicate effects.
