---
type: SecurityPractice
title: "Restrict cross-origin resource embedding"
description: "Set an appropriate Cross-Origin-Resource-Policy on sensitive resources and verify unintended embedding is blocked."
tags: [web, privacy]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/XS_Leaks_Cheat_Sheet.md"
    title: "OWASP — Cross-site leaks Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Restrict cross-origin resource embedding

## When it applies

Observable load behavior can disclose private state to another origin.

## What to check

Set an appropriate Cross-Origin-Resource-Policy on sensitive resources and verify
unintended embedding is blocked.
