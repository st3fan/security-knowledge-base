---
type: SecurityPractice
title: "Protect trusted schema files"
description: "Restrict schema modification permissions and prevent documents from selecting untrusted replacement schemas."
tags: [xml, input-validation, file-handling]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/XML_Security_Cheat_Sheet.md"
    title: "OWASP — XML Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Protect trusted schema files

## When it applies

A substituted validation schema can admit unauthorized content.

## What to check

Restrict schema modification permissions and prevent documents from selecting
untrusted replacement schemas.
