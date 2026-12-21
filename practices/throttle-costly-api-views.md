---
type: SecurityPractice
title: "Throttle costly API views"
description: "Inspect default throttle classes and per-view overrides."
tags: [django, python, api, resource-limits]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Django_REST_Framework_Cheat_Sheet.md"
    title: "OWASP — Django REST Framework (DRF) Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/FastAPI_Security_Cheat_Sheet.md"
    title: "OWASP — FastAPI Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/REST_Assessment_Cheat_Sheet.md"
    title: "OWASP — REST Assessment Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Throttle costly API views

## When it applies

Repeated requests can monopolize a costly endpoint.

## What to check

Inspect default throttle classes and per-view overrides. Exercise quota behavior for
anonymous and authenticated clients.
