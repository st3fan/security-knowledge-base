---
type: SecurityPractice
title: "Isolate newly opened tabs"
description: "Verify untrusted destinations open without an accessible opener reference."
tags: [web, javascript]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/HTML5_Security_Cheat_Sheet.md"
    title: "OWASP — HTML5 Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Isolate newly opened tabs

## When it applies

A new page may manipulate the originating window.

## What to check

Verify untrusted destinations open without an accessible opener reference.
