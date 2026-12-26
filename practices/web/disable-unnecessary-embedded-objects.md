---
type: SecurityPractice
title: "Disable unnecessary embedded objects"
description: "Verify `object-src` denies plugin content where it is unused."
tags: [web, csp]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Content_Security_Policy_Cheat_Sheet.md"
    title: "OWASP — Content Security Policy Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Disable unnecessary embedded objects

## When it applies

Embedded active content can escape expected script controls.

## What to check

Verify `object-src` denies plugin content where it is unused.
