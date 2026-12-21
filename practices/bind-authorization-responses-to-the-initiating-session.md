---
type: SecurityPractice
title: "Bind authorization responses to the initiating session"
description: "Verify transaction-specific CSRF protection using supported PKCE, an appropriate nonce or validated state."
tags: [oauth, authentication, csrf]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/OAuth2_Cheat_Sheet.md"
    title: "OWASP — OAuth 2.0 Protocol Cheatsheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Bind authorization responses to the initiating session

## When it applies

A callback may finish another user’s login transaction.

## What to check

Verify transaction-specific CSRF protection using supported PKCE, an appropriate
nonce or validated state.
