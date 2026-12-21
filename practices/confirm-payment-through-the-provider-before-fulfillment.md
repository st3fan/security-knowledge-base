---
type: SecurityPractice
title: "Confirm payment through the provider before fulfillment"
description: "Query the provider from the server and verify final status, order reference, amount and currency before releasing goods."
tags: [payments, business-logic]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Third_Party_Payment_Gateway_Integration_Cheat_Sheet.md"
    title: "OWASP — Secure Integration of Third-Party Payment Gateways Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Confirm payment through the provider before fulfillment

## When it applies

The browser return page can report an unverified success.

## What to check

Query the provider from the server and verify final status, order reference, amount
and currency before releasing goods.
