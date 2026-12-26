---
type: SecurityPractice
title: "Restrict certificate issuance with DNS policy"
description: "Where appropriate inspect CAA records and verify intended issuers and wildcard policy before renewal."
tags: [tls, transport-security, networking]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Transport_Layer_Security_Cheat_Sheet.md"
    x-redirects:
      - "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Transport_Layer_Protection_Cheat_Sheet.md"
    title: "OWASP — Transport Layer Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Restrict certificate issuance with DNS policy

## When it applies

Unrestricted issuance increases the authorities able to issue for a domain.

## What to check

Where appropriate inspect CAA records and verify intended issuers and wildcard
policy before renewal.
