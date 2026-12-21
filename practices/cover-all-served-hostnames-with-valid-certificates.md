---
type: SecurityPractice
title: "Cover all served hostnames with valid certificates"
description: "Compare every public hostname with certificate subject alternative names and verify hostname checks remain enabled."
tags: [tls, transport-security]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Transport_Layer_Security_Cheat_Sheet.md"
    x-redirects:
      - "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Transport_Layer_Protection_Cheat_Sheet.md"
    title: "OWASP — Transport Layer Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Cover all served hostnames with valid certificates

## When it applies

A certificate may match the primary hostname but omit alternate routes.

## What to check

Compare every public hostname with certificate subject alternative names and verify
hostname checks remain enabled.
