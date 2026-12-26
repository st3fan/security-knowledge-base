---
type: SecurityPractice
title: "Reject stale webhook deliveries"
description: "Verify a signed timestamp within the allowed tolerance and reject invalid freshness evidence."
tags: [api, authentication]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Webhook_Security_Cheat_Sheet.md"
    title: "OWASP — Webhook Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Reject stale webhook deliveries

## When it applies

Previously authentic requests may be replayed outside the delivery window.

## What to check

Verify a signed timestamp within the allowed tolerance and reject invalid freshness
evidence.
