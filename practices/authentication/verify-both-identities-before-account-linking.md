---
type: SecurityPractice
title: "Verify both identities before account linking"
description: "Require an authenticated session for the existing account and validate fresh proof for the identity being added."
tags: [authentication, oidc]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Authentication_Cheat_Sheet.md"
    title: "OWASP — Authentication Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Verify both identities before account linking

## When it applies

Matching email attributes alone can join unrelated identities.

## What to check

Require an authenticated session for the existing account and validate fresh proof
for the identity being added.
