---
type: SecurityPractice
title: "Verify mailbox control before activation"
description: "Check the address remains untrusted until a fresh verification challenge succeeds."
tags: [email, authentication]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Email_Validation_and_Verification_Cheat_Sheet.md"
    title: "OWASP — Email Validation and Verification in Identity Systems Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Verify mailbox control before activation

## When it applies

An unverified address can reserve another person’s account.

## What to check

Check the address remains untrusted until a fresh verification challenge succeeds.
