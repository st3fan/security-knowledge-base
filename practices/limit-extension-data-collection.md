---
type: SecurityPractice
title: "Limit extension data collection"
description: "Inspect transmitted and persisted fields against the minimum needed by each feature."
tags: [browser-extensions, web, privacy]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Browser_Extension_Vulnerabilities_Cheat_Sheet.md"
    title: "OWASP — Browser Extension Security Vulnerabilities Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Limit extension data collection

## When it applies

Browsing content can leak through storage or telemetry.

## What to check

Inspect transmitted and persisted fields against the minimum needed by each feature.
