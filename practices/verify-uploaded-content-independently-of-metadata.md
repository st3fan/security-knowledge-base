---
type: SecurityPractice
title: "Verify uploaded content independently of metadata"
description: "Check signatures and format parsing against permitted content."
tags: [file-handling, input-validation]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/File_Upload_Cheat_Sheet.md"
    title: "OWASP — File Upload Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Verify uploaded content independently of metadata

## When it applies

An uploader controls the declared media type.

## What to check

Check signatures and format parsing against permitted content. Reject mismatches
even with an allowed suffix.
