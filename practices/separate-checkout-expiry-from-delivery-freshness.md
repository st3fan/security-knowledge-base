---
type: SecurityPractice
title: "Separate checkout expiry from delivery freshness"
description: "Check delivery authentication and timestamp independently of order state."
tags: [payments, business-logic]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Third_Party_Payment_Gateway_Integration_Cheat_Sheet.md"
    title: "OWASP — Secure Integration of Third-Party Payment Gateways Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Separate checkout expiry from delivery freshness

## When it applies

A provider may retry a legitimate event after checkout expires.

## What to check

Check delivery authentication and timestamp independently of order state. Reconcile
late successful payments against the order.
