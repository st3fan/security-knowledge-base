---
type: SecurityPractice
title: "Bind authorization codes with PKCE"
description: "Generate a fresh verifier per transaction and require the matching S256 challenge during redemption."
tags: [oauth, authentication]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/OAuth2_Cheat_Sheet.md"
    title: "OWASP — OAuth 2.0 Protocol Cheatsheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Bind authorization codes with PKCE

## When it applies

An intercepted authorization code may be redeemed by another client.

## What to check

Generate a fresh verifier per transaction and require the matching S256 challenge
during redemption. Reject downgrade attempts.
