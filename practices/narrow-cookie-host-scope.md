---
type: SecurityPractice
title: "Narrow cookie host scope"
description: "Omit the Domain attribute where possible and verify the cookie is sent only to intended hosts."
tags: [sessions, web]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Session_Management_Cheat_Sheet.md"
    title: "OWASP — Session Management Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Subdomain_Takeover_Prevention_Cheat_Sheet.md"
    title: "OWASP — Subdomain Takeover Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Narrow cookie host scope

## When it applies

Sibling applications can receive broadly scoped session credentials.

## What to check

Omit the Domain attribute where possible and verify the cookie is sent only to
intended hosts.
