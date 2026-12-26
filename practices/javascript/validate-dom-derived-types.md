---
type: SecurityPractice
title: "Validate DOM-derived types"
description: "Check type and allowed values before DOM properties influence script sources or navigation."
tags: [javascript, web, xss, input-validation]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/DOM_Clobbering_Prevention_Cheat_Sheet.md"
    title: "OWASP — DOM Clobbering Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Validate DOM-derived types

## When it applies

An expected string may resolve to an element or collection.

## What to check

Check type and allowed values before DOM properties influence script sources or
navigation.
