---
type: SecurityPractice
title: "Prevent script access to session cookies"
description: "Check authentication cookies carry HttpOnly and application scripts do not depend on reading them."
tags: [sessions, web, xss]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Session_Management_Cheat_Sheet.md"
    title: "OWASP — Session Management Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Prevent script access to session cookies

## When it applies

Script-readable bearer cookies can be copied outside the browser.

## What to check

Check authentication cookies carry HttpOnly and application scripts do not depend on
reading them.
