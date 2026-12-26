---
type: SecurityPractice
title: "Track DNS ownership against live resources"
description: "Reconcile DNS records with active resources and responsible teams."
tags: [networking, cloud]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Subdomain_Takeover_Prevention_Cheat_Sheet.md"
    title: "OWASP — Subdomain Takeover Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Track DNS ownership against live resources

## When it applies

Unowned aliases can survive service migrations.

## What to check

Reconcile DNS records with active resources and responsible teams. Alert on dangling
targets.
