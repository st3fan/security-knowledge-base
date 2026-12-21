---
type: SecurityPractice
title: "Authorize server actions directly"
description: "Verify every server action validates the caller and target before mutation even when middleware runs."
tags: [nextjs, javascript, web, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Nextjs_Security_Cheat_Sheet.md"
    title: "OWASP — Next.js Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Authorize server actions directly

## When it applies

An action can be invoked independently of the page presenting it.

## What to check

Verify every server action validates the caller and target before mutation even when
middleware runs.
