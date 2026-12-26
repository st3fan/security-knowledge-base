---
type: SecurityPractice
title: "Correlate batch authorization results"
description: "Match each result to its original action and resource."
tags: [authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Authorization_Decisions_And_Output_Handling_Cheat_Sheet.md"
    title: "OWASP — Authorization Decisions and Output Handling Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Correlate batch authorization results

## When it applies

A missing result can shift permissions to the wrong object.

## What to check

Match each result to its original action and resource. Reject ambiguous or
incomplete mappings.
