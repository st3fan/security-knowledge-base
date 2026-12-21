---
type: SecurityPractice
title: "Exclude privileged fields from serialization"
description: "Check sensitive members are excluded and trusted state is reconstructed independently."
tags: [deserialization, privacy]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Deserialization_Cheat_Sheet.md"
    title: "OWASP — Deserialization Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Exclude privileged fields from serialization

## When it applies

Round trips can disclose secrets or restore attacker-controlled privileges.

## What to check

Check sensitive members are excluded and trusted state is reconstructed
independently.
