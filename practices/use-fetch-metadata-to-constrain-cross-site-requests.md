---
type: SecurityPractice
title: "Use fetch metadata to constrain cross-site requests"
description: "Check request site and destination against intended navigation or embedding patterns."
tags: [web, privacy]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/XS_Leaks_Cheat_Sheet.md"
    title: "OWASP — Cross-site leaks Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Use fetch metadata to constrain cross-site requests

## When it applies

Sensitive routes may be reached through unintended browser resource types.

## What to check

Check request site and destination against intended navigation or embedding
patterns. Define fallback behavior for missing metadata.
