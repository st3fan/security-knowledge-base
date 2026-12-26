---
type: SecurityPractice
title: "Separate production and development accounts"
description: "Inspect account or project separation and review each cross-environment trust grant."
tags: [cloud, infrastructure]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Secure_Cloud_Architecture_Cheat_Sheet.md"
    title: "OWASP — Cloud Architecture Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Separate production and development accounts

## When it applies

Shared administrative boundaries can expose production resources to test workloads.

## What to check

Inspect account or project separation and review each cross-environment trust grant.
