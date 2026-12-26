---
type: SecurityPractice
title: "Constrain signed storage URLs"
description: "Verify each link covers only the intended object, operation and short validity period."
tags: [cloud, infrastructure, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Secure_Cloud_Architecture_Cheat_Sheet.md"
    title: "OWASP — Cloud Architecture Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Constrain signed storage URLs

## When it applies

Possession of a signed link can grant access without another identity check.

## What to check

Verify each link covers only the intended object, operation and short validity
period.
