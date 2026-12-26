---
type: SecurityPractice
title: "Distinguish encoding from confidentiality"
description: "Trace the transformation protecting private data and verify an actual confidentiality control exists where secrecy is required."
tags: [code-review, cryptography]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Security_Terminology_Cheat_Sheet.md"
    title: "OWASP — Security Terminology Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Distinguish encoding from confidentiality

## When it applies

A reversible transport encoding can look like secret protection.

## What to check

Trace the transformation protecting private data and verify an actual
confidentiality control exists where secrecy is required.
