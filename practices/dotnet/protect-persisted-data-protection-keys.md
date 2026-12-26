---
type: SecurityPractice
title: "Protect persisted data protection keys"
description: "Check configured key storage has restricted access and explicit encryption at rest."
tags: [dotnet, web, cryptography]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/DotNet_Security_Cheat_Sheet.md"
    title: "OWASP — DotNet Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Protect persisted data protection keys

## When it applies

Custom key persistence can disable default at-rest protection.

## What to check

Check configured key storage has restricted access and explicit encryption at rest.
