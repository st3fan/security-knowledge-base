---
type: SecurityPractice
title: "Authenticate webhook deliveries over original bytes"
description: "Verify the provider signature over its specified raw input before parsing or applying side effects."
tags: [api, authentication]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Webhook_Security_Cheat_Sheet.md"
    title: "OWASP — Webhook Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Authenticate webhook deliveries over original bytes

## When it applies

Re-serialization can change signed data or leave consumed fields unverified.

## What to check

Verify the provider signature over its specified raw input before parsing or
applying side effects.
