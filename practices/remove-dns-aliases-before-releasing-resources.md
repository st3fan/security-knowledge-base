---
type: SecurityPractice
title: "Remove DNS aliases before releasing resources"
description: "Check teardown automation removes dependent DNS records before releasing the hosting binding."
tags: [networking, cloud]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Subdomain_Takeover_Prevention_Cheat_Sheet.md"
    title: "OWASP — Subdomain Takeover Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Remove DNS aliases before releasing resources

## When it applies

A surviving alias may point to a resource another customer can claim.

## What to check

Check teardown automation removes dependent DNS records before releasing the hosting
binding.
