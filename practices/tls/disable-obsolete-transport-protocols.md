---
type: SecurityPractice
title: "Disable obsolete transport protocols"
description: "Prefer TLS 1.3 and limit compatibility to securely configured TLS 1.2 where needed."
tags: [tls, transport-security]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Transport_Layer_Security_Cheat_Sheet.md"
    x-redirects:
      - "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Transport_Layer_Protection_Cheat_Sheet.md"
    title: "OWASP — Transport Layer Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Disable obsolete transport protocols

## When it applies

Legacy negotiation can weaken otherwise secure connections.

## What to check

Prefer TLS 1.3 and limit compatibility to securely configured TLS 1.2 where needed.
Verify older protocols are refused.
