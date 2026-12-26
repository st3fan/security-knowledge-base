---
type: SecurityPractice
title: "Remove card verification data after authorization"
description: "Inspect persistence, analytics and backups for retained card verification codes or PIN data after authorization."
tags: [payments, business-logic, privacy]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Third_Party_Payment_Gateway_Integration_Cheat_Sheet.md"
    title: "OWASP — Secure Integration of Third-Party Payment Gateways Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Remove card verification data after authorization

## When it applies

Persisted authentication data can be recovered from logs or storage.

## What to check

Inspect persistence, analytics and backups for retained card verification codes or
PIN data after authorization.
