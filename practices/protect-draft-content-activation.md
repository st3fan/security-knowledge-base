---
type: SecurityPractice
title: "Protect draft content activation"
description: "Require an authorized preview request before enabling draft mode and validate its redirect target."
tags: [nextjs, javascript, web]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Nextjs_Security_Cheat_Sheet.md"
    title: "OWASP — Next.js Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Protect draft content activation

## When it applies

Preview routes can reveal unpublished data.

## What to check

Require an authorized preview request before enabling draft mode and validate its
redirect target.
