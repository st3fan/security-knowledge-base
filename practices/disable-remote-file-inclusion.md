---
type: SecurityPractice
title: "Disable remote file inclusion"
description: "Verify `allow_url_include` is disabled in the active runtime configuration."
tags: [php, configuration, file-handling]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/PHP_Configuration_Cheat_Sheet.md"
    title: "OWASP — PHP Configuration Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Disable remote file inclusion

## When it applies

A remote resource should never become application code.

## What to check

Verify `allow_url_include` is disabled in the active runtime configuration.
