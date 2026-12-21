---
type: SecurityPractice
title: "Trace misuse cases to verification"
description: "Link each accepted case to its control and a test demonstrating the unwanted outcome is prevented."
tags: [threat-modeling, security-testing]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Abuse_Case_Cheat_Sheet.md"
    title: "OWASP — Abuse Case Cheat Sheet (Historical)"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Trace misuse cases to verification

## When it applies

A documented abuse case may never influence implementation.

## What to check

Link each accepted case to its control and a test demonstrating the unwanted outcome
is prevented.
