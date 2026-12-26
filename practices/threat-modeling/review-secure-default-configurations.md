---
type: SecurityPractice
title: "Review secure default configurations"
description: "Inspect the default deployment for unnecessary exposure and require explicit configuration to enable risky capabilities."
tags: [threat-modeling, configuration]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Secure_Product_Design_Cheat_Sheet.md"
    title: "OWASP — Secure Product Design Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Review secure default configurations

## When it applies

New installations often retain shipped settings.

## What to check

Inspect the default deployment for unnecessary exposure and require explicit
configuration to enable risky capabilities.
