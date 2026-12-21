---
type: SecurityPractice
title: "Render extension content as text"
description: "Trace page-derived values to text-only rendering APIs and test literal markup display."
tags: [browser-extensions, web, injection]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Browser_Extension_Vulnerabilities_Cheat_Sheet.md"
    title: "OWASP — Browser Extension Security Vulnerabilities Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Render extension content as text

## When it applies

Page data can inject markup into extension views.

## What to check

Trace page-derived values to text-only rendering APIs and test literal markup
display.
