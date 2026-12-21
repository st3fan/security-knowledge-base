---
type: SecurityPractice
title: "Require existing proof for factor replacement"
description: "Test that changing factors requires independent proof and triggers a notification to the owner."
tags: [authentication, mfa]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Multifactor_Authentication_Cheat_Sheet.md"
    title: "OWASP — Multifactor Authentication Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Require existing proof for factor replacement

## When it applies

A stolen session can enroll a new authenticator.

## What to check

Test that changing factors requires independent proof and triggers a notification to
the owner.
