---
type: SecurityPractice
title: "Authorize file retrieval independently"
description: "Test that another account cannot retrieve private uploads using an otherwise valid file reference."
tags: [file-handling, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/File_Upload_Cheat_Sheet.md"
    title: "OWASP — File Upload Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Authorize file retrieval independently

## When it applies

Public storage links may bypass owner checks.

## What to check

Test that another account cannot retrieve private uploads using an otherwise valid
file reference.
