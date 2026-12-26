---
type: SecurityPractice
title: "Verify authorization server identity"
description: "Check issuer binding for each callback before choosing a token endpoint."
tags: [oauth, authentication]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/OAuth2_Cheat_Sheet.md"
    title: "OWASP — OAuth 2.0 Protocol Cheatsheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Verify authorization server identity

## When it applies

A client using several issuers can confuse authorization responses.

## What to check

Check issuer binding for each callback before choosing a token endpoint.
