---
type: SecurityPractice
title: "Isolate user-controlled element names"
description: "Configure HTML sanitization to remove or namespace conflicting name and ID values."
tags: [javascript, web, xss]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/DOM_Clobbering_Prevention_Cheat_Sheet.md"
    title: "OWASP — DOM Clobbering Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Isolate user-controlled element names

## When it applies

Permitted markup can collide with application identifiers.

## What to check

Configure HTML sanitization to remove or namespace conflicting name and ID values.
