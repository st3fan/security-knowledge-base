---
type: SecurityPractice
title: "Avoid implicit DOM globals"
description: "Use declared local bindings and check code does not read security settings through implicit document or window names."
tags: [javascript, web, xss]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/DOM_Clobbering_Prevention_Cheat_Sheet.md"
    title: "OWASP — DOM Clobbering Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Avoid implicit DOM globals

## When it applies

Named elements can shadow properties used as application configuration.

## What to check

Use declared local bindings and check code does not read security settings through
implicit document or window names.
