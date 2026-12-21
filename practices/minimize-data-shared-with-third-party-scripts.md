---
type: SecurityPractice
title: "Minimize data shared with third-party scripts"
description: "Inspect the data layer for unnecessary personal fields and prefer an explicit limited data feed."
tags: [javascript, web, supply-chain, privacy]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Third_Party_Javascript_Management_Cheat_Sheet.md"
    title: "OWASP — Third Party JavaScript Management Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Minimize data shared with third-party scripts

## When it applies

Embedded code can read sensitive page state.

## What to check

Inspect the data layer for unnecessary personal fields and prefer an explicit
limited data feed.
