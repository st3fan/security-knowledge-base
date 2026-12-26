---
type: SecurityPractice
title: "Use prototype-free dictionaries"
description: "Use a Map or an object with a null prototype for untrusted dictionary keys."
tags: [javascript, input-validation]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Prototype_Pollution_Prevention_Cheat_Sheet.md"
    title: "OWASP — Prototype Pollution Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Use prototype-free dictionaries

## When it applies

Ordinary objects inherit keys that conflict with externally chosen names.

## What to check

Use a Map or an object with a null prototype for untrusted dictionary keys.
