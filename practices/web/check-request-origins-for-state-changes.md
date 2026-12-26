---
type: SecurityPractice
title: "Check request origins for state changes"
description: "Compare the complete source origin with the trusted target origin."
tags: [web, csrf]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.md"
    title: "OWASP — Cross-Site Request Forgery Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Check request origins for state changes

## When it applies

Cross-site submissions may arrive without a preflight.

## What to check

Compare the complete source origin with the trusted target origin. Define handling
for missing origin and referrer evidence.
