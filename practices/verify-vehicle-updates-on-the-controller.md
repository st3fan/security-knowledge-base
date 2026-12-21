---
type: SecurityPractice
title: "Verify vehicle updates on the controller"
description: "Check signed metadata, image integrity, hardware compatibility and rollback restrictions on the target controller."
tags: [automotive, embedded, supply-chain]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Automotive_Security_Cheat_Sheet.md"
    title: "OWASP — Automotive Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Verify vehicle updates on the controller

## When it applies

Transport protection ends before firmware installation.

## What to check

Check signed metadata, image integrity, hardware compatibility and rollback
restrictions on the target controller.
