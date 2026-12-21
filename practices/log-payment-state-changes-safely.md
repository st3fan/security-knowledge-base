---
type: SecurityPractice
title: "Log payment state changes safely"
description: "Correlate initiation, callback verification and fulfillment using event and order references without sensitive payloads."
tags: [payments, business-logic, logging]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Third_Party_Payment_Gateway_Integration_Cheat_Sheet.md"
    title: "OWASP — Secure Integration of Third-Party Payment Gateways Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Log payment state changes safely

## When it applies

Raw callback bodies can expose private payment details.

## What to check

Correlate initiation, callback verification and fulfillment using event and order
references without sensitive payloads.
