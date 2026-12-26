---
type: SecurityPractice
title: "Revoke access through unlinked identities"
description: "After unlinking, attempt sign-in with the removed identity and verify it cannot reach the original account."
tags: [authentication, oidc]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Authentication_Cheat_Sheet.md"
    title: "OWASP — Authentication Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Revoke access through unlinked identities

## When it applies

Removing a link in the interface can leave a working login path.

## What to check

After unlinking, attempt sign-in with the removed identity and verify it cannot
reach the original account.
