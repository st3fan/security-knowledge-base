---
type: SecurityPractice
title: "Bind requests to dedicated input objects"
description: "Use operation-specific request types exposing only permitted fields and map them explicitly to domain changes."
tags: [input-validation, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Mass_Assignment_Cheat_Sheet.md"
    title: "OWASP — Mass Assignment Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/REST_Assessment_Cheat_Sheet.md"
    title: "OWASP — REST Assessment Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Bind requests to dedicated input objects

## When it applies

Domain models can contain fields that clients must never set.

## What to check

Use operation-specific request types exposing only permitted fields and map them
explicitly to domain changes.
