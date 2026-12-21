---
type: SecurityPractice
title: "Inventory build tool versions"
description: "Record compiler, build engine and plugin versions for each release so affected outputs can be identified."
tags: [supply-chain, cicd]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.md"
    title: "OWASP — Software Supply Chain Security"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Inventory build tool versions

## When it applies

A compromised toolchain may affect releases lacking application changes.

## What to check

Record compiler, build engine and plugin versions for each release so affected
outputs can be identified.
