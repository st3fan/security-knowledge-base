---
type: SecurityPractice
title: "Canonicalize email identities consistently"
description: "Compare registration, login and recovery rules."
tags: [email, authentication]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Email_Validation_and_Verification_Cheat_Sheet.md"
    title: "OWASP — Email Validation and Verification in Identity Systems Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Canonicalize email identities consistently

## When it applies

Inconsistent normalization can merge distinct accounts.

## What to check

Compare registration, login and recovery rules. Normalize domains consistently and
avoid provider-specific local-part rewriting.
