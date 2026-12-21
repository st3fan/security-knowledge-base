---
type: SecurityPractice
title: "Clear pending login state on abort"
description: "Inspect the abort path for removal of temporary principals and credentials after failure."
tags: [java, authentication, secrets]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/JAAS_Cheat_Sheet.md"
    title: "OWASP — JAAS Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Clear pending login state on abort

## When it applies

Credentials from an unsuccessful attempt can remain in module state.

## What to check

Inspect the abort path for removal of temporary principals and credentials after
failure.
