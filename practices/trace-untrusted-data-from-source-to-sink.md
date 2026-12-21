---
type: SecurityPractice
title: "Trace untrusted data from source to sink"
description: "Follow each input through transformations and record which check protects the final interpreter or privileged call."
tags: [code-review, input-validation]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Secure_Code_Review_Cheat_Sheet.md"
    title: "OWASP — Secure Code Review Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Trace untrusted data from source to sink

## When it applies

Validation can be lost between parsing and a sensitive operation.

## What to check

Follow each input through transformations and record which check protects the final
interpreter or privileged call.
