---
type: SecurityPractice
title: "Use structured serializers for browser data"
description: "Check payloads use a maintained serializer and verify round trips preserve delimiter-containing fields."
tags: [web, javascript, output-encoding]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Web_Frontend_Security_Cheat_Sheet.md"
    title: "OWASP — Web Frontend Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Use structured serializers for browser data

## When it applies

Hand-built JSON or XML can mix untrusted values with syntax.

## What to check

Check payloads use a maintained serializer and verify round trips preserve
delimiter-containing fields.
