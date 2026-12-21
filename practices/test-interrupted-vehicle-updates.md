---
type: SecurityPractice
title: "Test interrupted vehicle updates"
description: "Interrupt installation on a simulator and verify recovery uses authenticated software without bypassing rollback rules."
tags: [automotive, embedded, security-testing]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Automotive_Security_Cheat_Sheet.md"
    title: "OWASP — Automotive Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Test interrupted vehicle updates

## When it applies

A partial installation can leave unsafe recovery paths.

## What to check

Interrupt installation on a simulator and verify recovery uses authenticated
software without bypassing rollback rules.
