---
type: SecurityPractice
title: "Authenticate external callers at ingress"
description: "Check that every external route passes the shared authentication layer before a trusted internal identity is issued."
tags: [authentication, microservices]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Authentication_Patterns_Cheat_Sheet.md"
    title: "OWASP — Authentication Patterns Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Authenticate external callers at ingress

## When it applies

Multiple services can interpret external credentials differently.

## What to check

Check that every external route passes the shared authentication layer before a
trusted internal identity is issued.
