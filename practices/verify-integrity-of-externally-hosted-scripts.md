---
type: SecurityPractice
title: "Verify integrity of externally hosted scripts"
description: "For fixed external assets verify subresource integrity metadata matches the approved version and changed bytes fail to load."
tags: [javascript, web, supply-chain]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Third_Party_Javascript_Management_Cheat_Sheet.md"
    title: "OWASP — Third Party JavaScript Management Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Verify integrity of externally hosted scripts

## When it applies

A changed third-party script can execute with page privileges.

## What to check

For fixed external assets verify subresource integrity metadata matches the approved
version and changed bytes fail to load.
