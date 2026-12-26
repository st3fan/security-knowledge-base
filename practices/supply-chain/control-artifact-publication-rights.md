---
type: SecurityPractice
title: "Control artifact publication rights"
description: "Inspect repository permissions and verify only approved identities can promote release artifacts."
tags: [supply-chain, cicd, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.md"
    title: "OWASP — Software Supply Chain Security"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Control artifact publication rights

## When it applies

Unauthorized publishers can replace trusted dependencies.

## What to check

Inspect repository permissions and verify only approved identities can promote
release artifacts.
