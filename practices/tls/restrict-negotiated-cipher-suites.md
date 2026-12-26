---
type: SecurityPractice
title: "Restrict negotiated cipher suites"
description: "Use a maintained secure configuration favoring authenticated encryption."
tags: [tls, transport-security, cryptography]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Transport_Layer_Security_Cheat_Sheet.md"
    x-redirects:
      - "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Transport_Layer_Protection_Cheat_Sheet.md"
      - "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/TLS_Cipher_String_Cheat_Sheet.md"
    title: "OWASP — Transport Layer Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/User_Privacy_Protection_Cheat_Sheet.md"
    title: "OWASP — User Privacy Protection Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Restrict negotiated cipher suites

## When it applies

Permissive defaults can leave obsolete suites available.

## What to check

Use a maintained secure configuration favoring authenticated encryption. Verify the
actual suites accepted by each listener.
