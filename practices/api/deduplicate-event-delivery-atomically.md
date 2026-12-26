---
type: SecurityPractice
title: "Deduplicate event delivery atomically"
description: "Persist the provider’s stable event identifier with the resulting state change."
tags: [api, concurrency]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Webhook_Security_Cheat_Sheet.md"
    title: "OWASP — Webhook Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Deduplicate event delivery atomically

## When it applies

A sender may retry the same event concurrently.

## What to check

Persist the provider’s stable event identifier with the resulting state change.
Verify concurrent retries cause one effect.
