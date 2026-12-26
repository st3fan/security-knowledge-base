---
type: SecurityPractice
title: "Validate addresses with an email parser"
description: "Use a maintained parser and test Unicode domains and ambiguous representations."
tags: [email, authentication, input-validation]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Email_Validation_and_Verification_Cheat_Sheet.md"
    title: "OWASP — Email Validation and Verification in Identity Systems Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Input_Validation_Cheat_Sheet.md"
    title: "OWASP — Input Validation Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Validate addresses with an email parser

## When it applies

Simplistic expressions can reject legitimate addresses or misinterpret domains.

## What to check

Use a maintained parser and test Unicode domains and ambiguous representations.
