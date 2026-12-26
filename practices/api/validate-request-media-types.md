---
type: SecurityPractice
title: "Validate request media types"
description: "Reject unsupported content types before dispatching to the parser."
tags: [api, web, input-validation]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/REST_Security_Cheat_Sheet.md"
    title: "OWASP — REST Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Validate request media types

## When it applies

A body parsed under unexpected rules can bypass validation.

## What to check

Reject unsupported content types before dispatching to the parser.
