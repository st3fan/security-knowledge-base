---
type: SecurityPractice
title: "Route private packages to trusted registries"
description: "Map internal namespaces to the intended registry and test missing private packages do not fall back to public resolution."
tags: [npm, dependencies, supply-chain]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/NPM_Security_Cheat_Sheet.md"
    title: "OWASP — NPM Security best practices"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Route private packages to trusted registries

## When it applies

Public resolution can select an unintended package with the same name.

## What to check

Map internal namespaces to the intended registry and test missing private packages
do not fall back to public resolution.
