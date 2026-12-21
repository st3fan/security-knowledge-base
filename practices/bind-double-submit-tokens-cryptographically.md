---
type: SecurityPractice
title: "Bind double-submit tokens cryptographically"
description: "For stateless defenses verify the token authenticator covers session-specific data and fresh randomness."
tags: [web, csrf, cryptography]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.md"
    title: "OWASP — Cross-Site Request Forgery Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Bind double-submit tokens cryptographically

## When it applies

Simply comparing cookie and request values can trust an injected cookie.

## What to check

For stateless defenses verify the token authenticator covers session-specific data
and fresh randomness.
