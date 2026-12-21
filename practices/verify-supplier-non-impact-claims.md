---
type: SecurityPractice
title: "Verify supplier non-impact claims"
description: "Match the supplier’s justification to the actual artifact, configuration and usage before suppressing a finding."
tags: [dependencies, vulnerability-management]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.md"
    title: "OWASP — Vulnerable Dependency Management Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Verify supplier non-impact claims

## When it applies

An advisory exception may assume a different deployment configuration.

## What to check

Match the supplier’s justification to the actual artifact, configuration and usage
before suppressing a finding.
