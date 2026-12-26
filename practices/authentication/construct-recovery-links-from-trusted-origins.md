---
type: SecurityPractice
title: "Construct recovery links from trusted origins"
description: "Build HTTPS reset links from trusted configuration and test that unexpected host values cannot alter the destination."
tags: [authentication, web]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Forgot_Password_Cheat_Sheet.md"
    title: "OWASP — Forgot Password Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Construct recovery links from trusted origins

## When it applies

Request host headers can influence where a recovery link points.

## What to check

Build HTTPS reset links from trusted configuration and test that unexpected host
values cannot alter the destination.
