---
type: SecurityPractice
title: "Use risk-based automation challenges"
description: "Check that suspicious requests receive proportionate challenges while normal users retain an accessible path."
tags: [bot-management]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Bot_Management_and_Anti-Automation_Cheat_Sheet.md"
    title: "OWASP — Bot Management and Anti-Automation Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Credential_Stuffing_Prevention_Cheat_Sheet.md"
    title: "OWASP — Credential Stuffing Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Use risk-based automation challenges

## When it applies

Blanket blocking can exclude legitimate users.

## What to check

Check that suspicious requests receive proportionate challenges while normal users
retain an accessible path.
