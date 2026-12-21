---
type: SecurityPractice
title: "Limit dependency lifecycle scripts"
description: "Disable install scripts by default where practical and review explicit exceptions before enabling them."
tags: [npm, dependencies, supply-chain]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/NPM_Security_Cheat_Sheet.md"
    title: "OWASP — NPM Security best practices"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Limit dependency lifecycle scripts

## When it applies

Package installation can execute third-party code.

## What to check

Disable install scripts by default where practical and review explicit exceptions
before enabling them.
