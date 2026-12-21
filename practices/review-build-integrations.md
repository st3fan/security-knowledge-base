---
type: SecurityPractice
title: "Review build integrations"
description: "Compare each integration’s grants and maintained version with its actual build responsibilities."
tags: [cicd, supply-chain]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/CI_CD_Security_Cheat_Sheet.md"
    title: "OWASP — CI/CD Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Review build integrations

## When it applies

Plugins may inherit authority over code and releases.

## What to check

Compare each integration’s grants and maintained version with its actual build
responsibilities.
