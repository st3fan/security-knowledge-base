---
type: SecurityPractice
title: "Require router authorization dependencies"
description: "Inspect router defaults and verify protected routes require both authenticated identity and necessary scopes."
tags: [fastapi, python, api, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/FastAPI_Security_Cheat_Sheet.md"
    title: "OWASP — FastAPI Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Require router authorization dependencies

## When it applies

A forgotten dependency can expose a new handler.

## What to check

Inspect router defaults and verify protected routes require both authenticated
identity and necessary scopes.
