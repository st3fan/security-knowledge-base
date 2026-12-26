---
type: SecurityPractice
title: "Recalculate order totals on the server"
description: "Recompute totals from trusted prices and approved discounts at checkout."
tags: [business-logic, payments]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Business_Logic_Security_Cheat_Sheet.md"
    title: "OWASP — Business Logic Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Third_Party_Payment_Gateway_Integration_Cheat_Sheet.md"
    title: "OWASP — Secure Integration of Third-Party Payment Gateways Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Recalculate order totals on the server

## When it applies

Clients can supply stale or altered prices.

## What to check

Recompute totals from trusted prices and approved discounts at checkout. Test
altered client totals.
