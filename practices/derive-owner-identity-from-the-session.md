---
type: SecurityPractice
title: "Derive owner identity from the session"
description: "Compare the mutation target with authenticated identity and reject inconsistent client ownership claims."
tags: [authorization, api, sessions]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.md"
    title: "OWASP — Insecure Direct Object Reference Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Derive owner identity from the session

## When it applies

A submitted owner field can redirect an update to another account.

## What to check

Compare the mutation target with authenticated identity and reject inconsistent
client ownership claims.
