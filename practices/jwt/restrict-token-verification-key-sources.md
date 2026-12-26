---
type: SecurityPractice
title: "Restrict token verification key sources"
description: "Resolve keys only from configured issuer trust stores and reject unapproved key locations."
tags: [jwt, authentication]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/JSON_Web_Token_Cheat_Sheet.md"
    title: "OWASP — JSON Web Token Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Restrict token verification key sources

## When it applies

A token can name key material outside the issuer’s control.

## What to check

Resolve keys only from configured issuer trust stores and reject unapproved key
locations.
