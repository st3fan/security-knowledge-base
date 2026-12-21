---
type: SecurityPractice
title: "Replace infrastructure from reviewed definitions"
description: "Inspect rollout records for replacement from controlled images and investigate unexpected runtime differences."
tags: [infrastructure, cloud]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Infrastructure_as_Code_Security_Cheat_Sheet.md"
    title: "OWASP — Infrastructure as Code Security Cheatsheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Replace infrastructure from reviewed definitions

## When it applies

Manual repairs create drift and weaken reproducibility.

## What to check

Inspect rollout records for replacement from controlled images and investigate
unexpected runtime differences.
