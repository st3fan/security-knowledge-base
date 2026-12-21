---
type: SecurityPractice
title: "Restrict XML transformation resource access"
description: "Set external access restrictions on validators and transformation factories as well as the initial parser."
tags: [xml, file-handling]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/XML_External_Entity_Prevention_Cheat_Sheet.md"
    title: "OWASP — XML External Entity Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Restrict XML transformation resource access

## When it applies

Schema validation and stylesheet processors may fetch external files independently.

## What to check

Set external access restrictions on validators and transformation factories as well
as the initial parser.
