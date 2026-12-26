---
type: SecurityPractice
title: "Publish principals only after login commits"
description: "Trace module login and commit methods."
tags: [java, authentication]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/JAAS_Cheat_Sheet.md"
    title: "OWASP — JAAS Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Publish principals only after login commits

## When it applies

A partially successful login can leave an unauthorized identity attached.

## What to check

Trace module login and commit methods. Verify failed module combinations never
publish principals to the subject.
