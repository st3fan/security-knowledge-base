---
type: SecurityPractice
title: "Invalidate framework tickets after security changes"
description: "Verify security stamp updates and test that existing tickets fail at the configured revalidation point."
tags: [dotnet, web, sessions]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/DotNet_Security_Cheat_Sheet.md"
    title: "OWASP — DotNet Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Invalidate framework tickets after security changes

## When it applies

A persistent authentication cookie may outlive a password or privilege change.

## What to check

Verify security stamp updates and test that existing tickets fail at the configured
revalidation point.
