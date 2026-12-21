---
type: SecurityPractice
title: "Avoid races during file resolution"
description: "Inspect file operations for directory-relative safe opening and no-follow guarantees where directories are writable."
tags: [file-handling, input-validation, concurrency]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Path_Traversal_Prevention_Cheat_Sheet.md"
    title: "OWASP — Path Traversal Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Avoid races during file resolution

## When it applies

A symbolic link can change between validation and access.

## What to check

Inspect file operations for directory-relative safe opening and no-follow guarantees
where directories are writable.
