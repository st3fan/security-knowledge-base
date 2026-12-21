---
type: SecurityPractice
title: "Sign canonical screening receipts"
description: "Verify both signing and verification use the same canonical JSON serialization and cover the decision fields."
tags: [agents, payments, cryptography]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/AML_Sanctions_AI_Agent_Payments_Cheat_Sheet.md"
    title: "OWASP — AML and Sanctions Compliance for AI Agent Payments Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Sign canonical screening receipts

## When it applies

Different encodings can make audit evidence ambiguous.

## What to check

Verify both signing and verification use the same canonical JSON serialization and
cover the decision fields.
