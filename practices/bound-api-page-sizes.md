---
type: SecurityPractice
title: "Bound API page sizes"
description: "Check pagination defaults and upper bounds on client-requested page size."
tags: [django, python, api, resource-limits]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Django_REST_Framework_Cheat_Sheet.md"
    title: "OWASP — Django REST Framework (DRF) Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Bound API page sizes

## When it applies

Unrestricted collection responses can exhaust server resources.

## What to check

Check pagination defaults and upper bounds on client-requested page size.
