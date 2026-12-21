---
type: SecurityPractice
title: "Remove unused application routes"
description: "Compare registered production endpoints with the intended route inventory and remove leftover development handlers."
tags: [nodejs, javascript, configuration]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Nodejs_Security_Cheat_Sheet.md"
    title: "OWASP — NodeJS Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Remove unused application routes

## When it applies

Sample handlers can remain accessible in production.

## What to check

Compare registered production endpoints with the intended route inventory and remove
leftover development handlers.
