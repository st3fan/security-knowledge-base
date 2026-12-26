---
type: SecurityPractice
title: "Separate sensitive browsing contexts"
description: "Check Cross-Origin-Opener-Policy isolates sensitive pages while intended authentication flows still work."
tags: [web, privacy]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/XS_Leaks_Cheat_Sheet.md"
    title: "OWASP — Cross-site leaks Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Separate sensitive browsing contexts

## When it applies

An external opener can infer state from a linked window.

## What to check

Check Cross-Origin-Opener-Policy isolates sensitive pages while intended
authentication flows still work.
