---
type: SecurityPractice
title: "Allowlist component properties"
description: "Map only permitted values into component props and reject untrusted property bags."
tags: [react, javascript, web, input-validation]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/React_Security_Cheat_Sheet.md"
    title: "OWASP — React Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Allowlist component properties

## When it applies

Spreading an external object can set unexpected rendering options.

## What to check

Map only permitted values into component props and reject untrusted property bags.
