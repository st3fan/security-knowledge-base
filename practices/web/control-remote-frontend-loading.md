---
type: SecurityPractice
title: "Control remote frontend loading"
description: "Restrict module locations and verify the deployed artifact corresponds to an approved release."
tags: [web, javascript, supply-chain]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Micro_Frontend_Security_Cheat_Sheet.md"
    title: "OWASP — Micro-Frontend Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Control remote frontend loading

## When it applies

A remotely supplied module executes with host application privileges.

## What to check

Restrict module locations and verify the deployed artifact corresponds to an
approved release.
