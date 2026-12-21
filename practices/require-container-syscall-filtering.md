---
type: SecurityPractice
title: "Require container syscall filtering"
description: "Inspect the active seccomp profile and investigate unconfined workloads."
tags: [docker, infrastructure]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Docker_Security_Cheat_Sheet.md"
    title: "OWASP — Docker Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Require container syscall filtering

## When it applies

Unrestricted system calls expose additional kernel interfaces.

## What to check

Inspect the active seccomp profile and investigate unconfined workloads.
