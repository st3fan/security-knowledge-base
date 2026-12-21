---
type: SecurityPractice
title: "Keep container hosts and engines patched"
description: "Compare deployed kernel and engine versions with supported patch levels and verify replacement hosts receive updates."
tags: [docker, infrastructure, vulnerability-management]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Docker_Security_Cheat_Sheet.md"
    title: "OWASP — Docker Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Keep container hosts and engines patched

## When it applies

A vulnerable host can undermine isolation across every workload.

## What to check

Compare deployed kernel and engine versions with supported patch levels and verify
replacement hosts receive updates.
