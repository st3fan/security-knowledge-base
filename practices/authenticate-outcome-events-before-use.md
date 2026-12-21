---
type: SecurityPractice
title: "Authenticate outcome events before use"
description: "Verify the event authenticator against the received payload before any field changes settlement or model state."
tags: [ai, advertising, authentication]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/AI-Powered_Advertising_Systems_Security_Cheat_Sheet.md"
    title: "OWASP — AI-Powered Advertising Systems Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Authenticate outcome events before use

## When it applies

Fabricated conversions can influence payouts and training.

## What to check

Verify the event authenticator against the received payload before any field changes
settlement or model state.
