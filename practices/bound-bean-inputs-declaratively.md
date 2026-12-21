---
type: SecurityPractice
title: "Bound bean inputs declaratively"
description: "Apply size, format or numeric constraints on request fields and verify boundary failures before persistence."
tags: [java, input-validation]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Bean_Validation_Cheat_Sheet.md"
    title: "OWASP — Bean Validation Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Bound bean inputs declaratively

## When it applies

Oversized or malformed fields can reach business logic.

## What to check

Apply size, format or numeric constraints on request fields and verify boundary
failures before persistence.
