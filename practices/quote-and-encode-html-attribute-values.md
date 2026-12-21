---
type: SecurityPractice
title: "Quote and encode HTML attribute values"
description: "Keep attribute names fixed and safe."
tags: [web, xss, output-encoding]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.md"
    title: "OWASP — Cross Site Scripting Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Quote and encode HTML attribute values

## When it applies

Untrusted data can break out of an attribute.

## What to check

Keep attribute names fixed and safe. Use quoted values with attribute-context
encoding.
