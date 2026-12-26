---
type: SecurityPractice
title: "Construct dynamic views with DOM APIs"
description: "Create nodes explicitly and assign only safe properties with fixed names."
tags: [javascript, web, xss]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.md"
    title: "OWASP — DOM based XSS Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Construct dynamic views with DOM APIs

## When it applies

Concatenated markup mixes several parsing contexts.

## What to check

Create nodes explicitly and assign only safe properties with fixed names. Verify
untrusted strings stay data.
