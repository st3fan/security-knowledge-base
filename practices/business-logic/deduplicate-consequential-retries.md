---
type: SecurityPractice
title: "Deduplicate consequential retries"
description: "Submit the same idempotency key twice and verify only one business effect occurs."
tags: [business-logic, concurrency]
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

# Deduplicate consequential retries

## When it applies

Network retries can repeat an irreversible operation.

## What to check

Submit the same idempotency key twice and verify only one business effect occurs.
