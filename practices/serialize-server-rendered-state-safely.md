---
type: SecurityPractice
title: "Serialize server-rendered state safely"
description: "Use a serializer designed for HTML embedding and verify delimiter-containing strings cannot escape the data block."
tags: [react, javascript, web, xss]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/React_Security_Cheat_Sheet.md"
    title: "OWASP — React Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Serialize server-rendered state safely

## When it applies

Inline JSON can terminate its surrounding script context.

## What to check

Use a serializer designed for HTML embedding and verify delimiter-containing strings
cannot escape the data block.
