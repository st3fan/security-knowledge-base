---
type: SecurityPractice
title: "Prevent container privilege escalation"
description: "Check the runtime enables no-new-privileges and test the effective security context."
tags: [docker, infrastructure]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Docker_Security_Cheat_Sheet.md"
    title: "OWASP — Docker Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Prevent container privilege escalation

## When it applies

A process may gain rights when executing another program.

## What to check

Check the runtime enables no-new-privileges and test the effective security context.
