---
type: SecurityPractice
title: "Validate command options independently"
description: "Restrict arguments to permitted values and use an end-of-options delimiter where the program supports it."
tags: [injection, input-validation]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/OS_Command_Injection_Defense_Cheat_Sheet.md"
    title: "OWASP — OS Command Injection Defense Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Validate command options independently

## When it applies

A single argument may still select an unintended program option.

## What to check

Restrict arguments to permitted values and use an end-of-options delimiter where the
program supports it.
