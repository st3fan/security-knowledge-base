---
type: SecurityPractice
title: "Validate nested bean properties"
description: "Check cascading validation on nested fields and submit a valid parent containing an invalid child."
tags: [java, input-validation]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Bean_Validation_Cheat_Sheet.md"
    title: "OWASP — Bean Validation Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Validate nested bean properties

## When it applies

Constraints on child objects may never execute.

## What to check

Check cascading validation on nested fields and submit a valid parent containing an
invalid child.
