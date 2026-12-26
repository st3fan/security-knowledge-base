---
type: SecurityPractice
title: "Prioritize cryptographic migration by exposure"
description: "Compare protection lifetime and migration lead time when sequencing supported replacements."
tags: [cryptography]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Post_Quantum_Cryptography_Cheat_Sheet.md"
    title: "OWASP — Post-Quantum Cryptography Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Prioritize cryptographic migration by exposure

## When it applies

Long-lived confidential data and slow hardware refreshes may require earlier action.

## What to check

Compare protection lifetime and migration lead time when sequencing supported
replacements.
