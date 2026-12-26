---
type: SecurityPractice
title: "Restrict credentialed cross-origin reads"
description: "Enable credential sharing only on endpoints that require it and only for specifically trusted callers."
tags: [cors, web, sessions]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/CORS_Security_Cheat_Sheet.md"
    title: "OWASP — CORS Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/HTTP_Headers_Cheat_Sheet.md"
    title: "OWASP — HTTP Security Response Headers Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Restrict credentialed cross-origin reads

## When it applies

A trusted origin can read responses using the visitor’s credentials.

## What to check

Enable credential sharing only on endpoints that require it and only for
specifically trusted callers.
