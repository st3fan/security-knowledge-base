---
type: SecurityPractice
title: "Protect email address changes"
description: "Require renewed proof before replacement and confirm control of the new mailbox before switching."
tags: [email, authentication]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Email_Validation_and_Verification_Cheat_Sheet.md"
    title: "OWASP — Email Validation and Verification in Identity Systems Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Protect email address changes

## When it applies

A stolen session can redirect future recovery messages.

## What to check

Require renewed proof before replacement and confirm control of the new mailbox
before switching.
