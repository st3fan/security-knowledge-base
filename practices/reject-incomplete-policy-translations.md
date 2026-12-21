---
type: SecurityPractice
title: "Reject incomplete policy translations"
description: "Test missing attributes, nulls and unsupported expressions."
tags: [authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Authorization_Decisions_And_Output_Handling_Cheat_Sheet.md"
    title: "OWASP — Authorization Decisions and Output Handling Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Reject incomplete policy translations

## When it applies

Unsupported operators can silently weaken data restrictions.

## What to check

Test missing attributes, nulls and unsupported expressions. Require denial when
translation cannot preserve policy semantics.
