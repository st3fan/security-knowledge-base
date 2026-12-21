---
type: SecurityPractice
title: "Inventory cryptographic dependencies"
description: "Record affected uses, owners, versions, protected data and supported upgrade paths."
tags: [cryptography]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Post_Quantum_Cryptography_Cheat_Sheet.md"
    title: "OWASP — Post-Quantum Cryptography Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Inventory cryptographic dependencies

## When it applies

Algorithm dependencies can hide in libraries, hardware and external protocols.

## What to check

Record affected uses, owners, versions, protected data and supported upgrade paths.
