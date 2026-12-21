---
type: SecurityPractice
title: "Restrict container filesystem writes"
description: "Mount the root filesystem read-only and scope writable volumes to required paths."
tags: [docker, infrastructure]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Docker_Security_Cheat_Sheet.md"
    title: "OWASP — Docker Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Restrict container filesystem writes

## When it applies

Writable images allow runtime modification of application files.

## What to check

Mount the root filesystem read-only and scope writable volumes to required paths.
