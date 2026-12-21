---
type: SecurityPractice
title: "Check client bundles for private configuration"
description: "Inspect emitted assets and public environment variable prefixes for server-only secrets."
tags: [react, javascript, web, secrets]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/React_Security_Cheat_Sheet.md"
    title: "OWASP — React Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Check client bundles for private configuration

## When it applies

Build-time substitution can embed backend credentials in public code.

## What to check

Inspect emitted assets and public environment variable prefixes for server-only
secrets.
