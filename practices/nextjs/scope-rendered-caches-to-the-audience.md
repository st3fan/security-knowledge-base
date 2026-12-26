---
type: SecurityPractice
title: "Scope rendered caches to the audience"
description: "Review cache scope for user-specific responses."
tags: [nextjs, javascript, web, privacy]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Nextjs_Security_Cheat_Sheet.md"
    title: "OWASP — Next.js Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Scope rendered caches to the audience

## When it applies

A shared rendered page can leak one viewer’s data.

## What to check

Review cache scope for user-specific responses. Test sequential visits by different
accounts.
