---
type: SecurityPractice
title: "Limit wildcard DNS coverage"
description: "Review matching subdomains and replace broad records with explicit entries where practical."
tags: [networking, cloud]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Subdomain_Takeover_Prevention_Cheat_Sheet.md"
    title: "OWASP — Subdomain Takeover Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Limit wildcard DNS coverage

## When it applies

A wildcard can unexpectedly delegate unused names.

## What to check

Review matching subdomains and replace broad records with explicit entries where
practical.
