---
type: SecurityPractice
title: "Store mobile tokens in protected storage"
description: "Trace persisted credentials to platform-protected storage and check backup behavior."
tags: [mobile, secrets]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Mobile_Application_Security_Cheat_Sheet.md"
    title: "OWASP — Mobile Application Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Store mobile tokens in protected storage

## When it applies

General preferences and local files can expose reusable tokens.

## What to check

Trace persisted credentials to platform-protected storage and check backup behavior.
