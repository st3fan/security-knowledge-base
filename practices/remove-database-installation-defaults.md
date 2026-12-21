---
type: SecurityPractice
title: "Remove database installation defaults"
description: "Compare provisioning scripts with the intended account and feature inventory."
tags: [data-storage, configuration]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Database_Security_Cheat_Sheet.md"
    title: "OWASP — Database Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Remove database installation defaults

## When it applies

Unused sample accounts and services increase exposure.

## What to check

Compare provisioning scripts with the intended account and feature inventory.
Disable unnecessary defaults.
