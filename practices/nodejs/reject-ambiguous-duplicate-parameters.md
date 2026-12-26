---
type: SecurityPractice
title: "Reject ambiguous duplicate parameters"
description: "Define which parameters accept arrays."
tags: [nodejs, javascript, input-validation]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Nodejs_Security_Cheat_Sheet.md"
    title: "OWASP — NodeJS Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Reject ambiguous duplicate parameters

## When it applies

Different components may choose different occurrences of a parameter.

## What to check

Define which parameters accept arrays. Reject unexpected duplicates before
validation and business logic.
