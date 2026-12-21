---
type: SecurityPractice
title: "Test cryptographic migration end to end"
description: "Exercise representative clients, proxies and services together before rollout."
tags: [cryptography, security-testing]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Post_Quantum_Cryptography_Cheat_Sheet.md"
    title: "OWASP — Post-Quantum Cryptography Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Test cryptographic migration end to end

## When it applies

An intermediary can reject larger protocol messages or unfamiliar credentials.

## What to check

Exercise representative clients, proxies and services together before rollout. Check
fallback behavior.
