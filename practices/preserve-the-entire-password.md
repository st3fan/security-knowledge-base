---
type: SecurityPractice
title: "Preserve the entire password"
description: "Test two accepted passwords that differ only near the maximum length."
tags: [authentication]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Authentication_Cheat_Sheet.md"
    title: "OWASP — Authentication Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Preserve the entire password

## When it applies

Silent truncation can make distinct credentials equivalent.

## What to check

Test two accepted passwords that differ only near the maximum length. Reject
overlong input explicitly.
