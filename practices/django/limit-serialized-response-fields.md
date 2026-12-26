---
type: SecurityPractice
title: "Limit serialized response fields"
description: "Verify explicit output field lists and compare responses across roles."
tags: [django, python, api, privacy]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Django_REST_Framework_Cheat_Sheet.md"
    title: "OWASP — Django REST Framework (DRF) Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Limit serialized response fields

## When it applies

Model serializers can expose private fields added later.

## What to check

Verify explicit output field lists and compare responses across roles.
