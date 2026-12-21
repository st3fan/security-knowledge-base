---
type: SecurityPractice
title: "Pin container base images by digest"
description: "Verify the build uses a reviewed image digest and check the process for applying security updates."
tags: [nodejs, docker, supply-chain]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/NodeJS_Docker_Cheat_Sheet.md"
    title: "OWASP — Node.js Docker Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Pin container base images by digest

## When it applies

A floating tag can change the runtime between builds.

## What to check

Verify the build uses a reviewed image digest and check the process for applying
security updates.
