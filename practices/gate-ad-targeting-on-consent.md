---
type: SecurityPractice
title: "Gate ad targeting on consent"
description: "Trace consent and purpose checks to feature retrieval."
tags: [ai, advertising, privacy]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/AI-Powered_Advertising_Systems_Security_Cheat_Sheet.md"
    title: "OWASP — AI-Powered Advertising Systems Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Gate ad targeting on consent

## When it applies

A bidding model can consume personal features before a consent check runs.

## What to check

Trace consent and purpose checks to feature retrieval. Test revoked consent before a
bid is assembled.
