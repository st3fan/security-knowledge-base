---
type: SecurityPractice
title: "Keep sensitive framework files private"
description: "Inspect static directories and deployment artifacts for credentials and private application files."
tags: [ruby, rails, web, secrets]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Ruby_on_Rails_Cheat_Sheet.md"
    title: "OWASP — Ruby on Rails Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Keep sensitive framework files private

## When it applies

Configuration and backup files can become publicly served.

## What to check

Inspect static directories and deployment artifacts for credentials and private
application files.
