---
type: SecurityPractice
title: "Regression test dependency fixes"
description: "Exercise affected functionality against the patched version before promotion and retain the result."
tags: [dependencies, vulnerability-management, security-testing]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.md"
    title: "OWASP — Vulnerable Dependency Management Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Regression test dependency fixes

## When it applies

A security upgrade may change an application contract.

## What to check

Exercise affected functionality against the patched version before promotion and
retain the result.
