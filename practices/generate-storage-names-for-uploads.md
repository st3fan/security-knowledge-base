---
type: SecurityPractice
title: "Generate storage names for uploads"
description: "Use server-generated identifiers for storage and keep display names separate."
tags: [file-handling, laravel, symfony]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/File_Upload_Cheat_Sheet.md"
    title: "OWASP — File Upload Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Laravel_Cheat_Sheet.md"
    title: "OWASP — Laravel Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Symfony_Cheat_Sheet.md"
    title: "OWASP — Symfony Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Generate storage names for uploads

## When it applies

Client filenames can cause collisions or choose unintended paths.

## What to check

Use server-generated identifiers for storage and keep display names separate.
