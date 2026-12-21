---
type: SecurityPractice
title: "Limit container resources"
description: "Check effective memory, CPU and process limits under load."
tags: [docker, infrastructure, resource-limits]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Docker_Security_Cheat_Sheet.md"
    title: "OWASP — Docker Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Limit container resources

## When it applies

One container can exhaust shared host capacity.

## What to check

Check effective memory, CPU and process limits under load.
