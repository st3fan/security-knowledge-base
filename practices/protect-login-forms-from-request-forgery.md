---
type: SecurityPractice
title: "Protect login forms from request forgery"
description: "Check login requests validate a pre-authentication forgery defense and discard any temporary session after successful authentication."
tags: [csrf, web]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.md"
    title: "OWASP — Cross-Site Request Forgery Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Protect login forms from request forgery

## When it applies

A browser can be signed into an unintended account before the user starts working.

## What to check

Check login requests validate a pre-authentication forgery defense and discard any
temporary session after successful authentication.
