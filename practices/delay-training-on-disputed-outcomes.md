---
type: SecurityPractice
title: "Delay training on disputed outcomes"
description: "Check the training cutoff against the fraud review window."
tags: [ai, advertising, machine-learning]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/AI-Powered_Advertising_Systems_Security_Cheat_Sheet.md"
    title: "OWASP — AI-Powered Advertising Systems Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Delay training on disputed outcomes

## When it applies

Fraudulent rewards can shift bidding behavior before review.

## What to check

Check the training cutoff against the fraud review window. Confirm disputed events
remain quarantined.
