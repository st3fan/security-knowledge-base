---
type: SecurityPractice
title: "Narrow extension permissions"
description: "Compare manifest permissions with actual features."
tags: [browser-extensions, web, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Browser_Extension_Vulnerabilities_Cheat_Sheet.md"
    title: "OWASP — Browser Extension Security Vulnerabilities Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Narrow extension permissions

## When it applies

Broad host access exposes unrelated browsing activity.

## What to check

Compare manifest permissions with actual features. Request optional access only when
needed.
