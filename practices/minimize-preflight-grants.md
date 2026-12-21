---
type: SecurityPractice
title: "Minimize preflight grants"
description: "Compare allowed methods and headers with each route’s actual cross-origin requirements."
tags: [cors, web]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/CORS_Security_Cheat_Sheet.md"
    title: "OWASP — CORS Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Minimize preflight grants

## When it applies

Broad permissions can expose unintended request types.

## What to check

Compare allowed methods and headers with each route’s actual cross-origin
requirements.
