---
type: SecurityPractice
title: "Harden wrapped XML parsers"
description: "Verify wrappers consume the hardened reader or provide equivalent restrictions and test the actual unmarshal path."
tags: [xml, java]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/XML_External_Entity_Prevention_Cheat_Sheet.md"
    title: "OWASP — XML External Entity Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Harden wrapped XML parsers

## When it applies

A binding library can silently create a parser with different defaults.

## What to check

Verify wrappers consume the hardened reader or provide equivalent restrictions and
test the actual unmarshal path.
