---
type: SecurityPractice
title: "Keep deployment secrets out of builds"
description: "Check whether the target workload can retrieve its own credentials at runtime."
tags: [cicd, secrets]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/CI_CD_Security_Cheat_Sheet.md"
    title: "OWASP — CI/CD Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Keep deployment secrets out of builds

## When it applies

Compiling code rarely requires production credentials.

## What to check

Check whether the target workload can retrieve its own credentials at runtime.
Remove unnecessary pipeline access.
