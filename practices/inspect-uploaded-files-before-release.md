---
type: SecurityPractice
title: "Inspect uploaded files before release"
description: "Verify malware scanning or format-appropriate reconstruction completes before files become available."
tags: [file-handling]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/File_Upload_Cheat_Sheet.md"
    title: "OWASP — File Upload Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Inspect uploaded files before release

## When it applies

Accepted formats can carry harmful active content.

## What to check

Verify malware scanning or format-appropriate reconstruction completes before files
become available.
