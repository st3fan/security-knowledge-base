---
type: SecurityPractice
title: "Exclude development packages from runtime images"
description: "Inspect the final image for a clean production-only dependency installation."
tags: [nodejs, docker, dependencies]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/NodeJS_Docker_Cheat_Sheet.md"
    title: "OWASP — Node.js Docker Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Exclude development packages from runtime images

## When it applies

Build tools unnecessarily expand production dependencies.

## What to check

Inspect the final image for a clean production-only dependency installation.
