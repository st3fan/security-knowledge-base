---
type: SecurityPractice
title: "Restrict dynamic template selection"
description: "Resolve external choices through a fixed map of approved templates before rendering."
tags: [ruby, rails, web, file-handling]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Ruby_on_Rails_Cheat_Sheet.md"
    title: "OWASP — Ruby on Rails Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Restrict dynamic template selection

## When it applies

User-supplied render paths can select unintended files.

## What to check

Resolve external choices through a fixed map of approved templates before rendering.
