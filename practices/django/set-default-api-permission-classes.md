---
type: SecurityPractice
title: "Set default API permission classes"
description: "Check `DEFAULT_PERMISSION_CLASSES` and test an unannotated view without credentials."
tags: [django, python, api, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Django_REST_Framework_Cheat_Sheet.md"
    title: "OWASP — Django REST Framework (DRF) Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Set default API permission classes

## When it applies

A new view may inherit anonymous access.

## What to check

Check `DEFAULT_PERMISSION_CLASSES` and test an unannotated view without credentials.
