---
type: SecurityPractice
title: "Plan backup pins before key rotation"
description: "Where pinning is justified, review public key pins and preposition a backup."
tags: [tls, mobile]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Pinning_Cheat_Sheet.md"
    title: "OWASP — Pinning Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Plan backup pins before key rotation

## When it applies

Pinning a single certificate can break ordinary renewal.

## What to check

Where pinning is justified, review public key pins and preposition a backup. Test
rotation with an existing client build.
