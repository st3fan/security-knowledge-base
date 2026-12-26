---
type: SecurityPractice
title: "Assign permissions per function"
description: "Map each function to its required actions and constrain the execution role accordingly."
tags: [serverless, cloud, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Serverless_FaaS_Security_Cheat_Sheet.md"
    title: "OWASP — Serverless / FaaS Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Assign permissions per function

## When it applies

Shared execution roles let one function reach another’s resources.

## What to check

Map each function to its required actions and constrain the execution role
accordingly.
