---
type: SecurityPractice
title: "Protect mutations from safe method requests"
description: "Verify read-only methods such as GET do not alter application state."
tags: [web, csrf]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.md"
    title: "OWASP — Cross-Site Request Forgery Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Protect mutations from safe method requests

## When it applies

Navigation may trigger requests without forgery checks.

## What to check

Verify read-only methods such as GET do not alter application state.
