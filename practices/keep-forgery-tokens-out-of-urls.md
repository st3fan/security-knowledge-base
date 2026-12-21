---
type: SecurityPractice
title: "Keep forgery tokens out of URLs"
description: "Inspect generated links and request logs."
tags: [web, csrf, privacy]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.md"
    title: "OWASP — Cross-Site Request Forgery Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Keep forgery tokens out of URLs

## When it applies

Request targets can leak through history and logging.

## What to check

Inspect generated links and request logs. Carry tokens in request bodies or
dedicated headers.
