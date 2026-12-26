---
type: SecurityPractice
title: "Confine archive entries to the extraction root"
description: "Validate each resolved entry and link target before writing."
tags: [file-handling, input-validation]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Path_Traversal_Prevention_Cheat_Sheet.md"
    title: "OWASP — Path Traversal Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Confine archive entries to the extraction root

## When it applies

An archive can name files outside its destination.

## What to check

Validate each resolved entry and link target before writing. Reject entries outside
the extraction directory.
