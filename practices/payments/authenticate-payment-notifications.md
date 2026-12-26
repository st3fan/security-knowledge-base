---
type: SecurityPractice
title: "Authenticate payment notifications"
description: "Verify the provider’s callback authenticator before processing any event fields."
tags: [payments, business-logic, authentication]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Third_Party_Payment_Gateway_Integration_Cheat_Sheet.md"
    title: "OWASP — Secure Integration of Third-Party Payment Gateways Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Authenticate payment notifications

## When it applies

An unverified callback can trigger a false order update.

## What to check

Verify the provider’s callback authenticator before processing any event fields.
