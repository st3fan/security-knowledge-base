---
type: SecurityPractice
title: "Preserve payment delegation history"
description: "Trace each handoff to its initiating and receiving identities and the corresponding receipt."
tags: [agents, payments, logging]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/AML_Sanctions_AI_Agent_Payments_Cheat_Sheet.md"
    title: "OWASP — AML and Sanctions Compliance for AI Agent Payments Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Preserve payment delegation history

## When it applies

An intermediary agent can obscure who authorized a transfer.

## What to check

Trace each handoff to its initiating and receiving identities and the corresponding
receipt.
