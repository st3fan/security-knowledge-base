---
type: SecurityPractice
title: "Trust forwarded headers only from known proxies"
description: "Check the immediate peer against configured proxies and discard untrusted forwarded values."
tags: [input-validation, networking]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Input_Validation_Cheat_Sheet.md"
    title: "OWASP — Input Validation Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Trust forwarded headers only from known proxies

## When it applies

Requesters may supply routing metadata directly.

## What to check

Check the immediate peer against configured proxies and discard untrusted forwarded
values.
