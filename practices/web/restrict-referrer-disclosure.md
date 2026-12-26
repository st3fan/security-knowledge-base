---
type: SecurityPractice
title: "Restrict referrer disclosure"
description: "Inspect Referrer-Policy and test that cross-origin navigation omits sensitive path and query details."
tags: [web, configuration, privacy]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/HTTP_Headers_Cheat_Sheet.md"
    title: "OWASP — HTTP Security Response Headers Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Restrict referrer disclosure

## When it applies

Full request URLs can expose private paths to other origins.

## What to check

Inspect Referrer-Policy and test that cross-origin navigation omits sensitive path
and query details.
