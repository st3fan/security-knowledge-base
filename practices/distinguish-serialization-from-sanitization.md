---
type: SecurityPractice
title: "Distinguish serialization from sanitization"
description: "Verify the receiver validates decoded data and applies the correct protection for its eventual use."
tags: [code-review, input-validation]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Security_Terminology_Cheat_Sheet.md"
    title: "OWASP — Security Terminology Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Distinguish serialization from sanitization

## When it applies

Converting a value to a transport format can leave dangerous content intact.

## What to check

Verify the receiver validates decoded data and applies the correct protection for
its eventual use.
