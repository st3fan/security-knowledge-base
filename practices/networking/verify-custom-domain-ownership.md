---
type: SecurityPractice
title: "Verify custom domain ownership"
description: "Require the provider’s ownership verification before activating a custom hostname."
tags: [networking, cloud]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Subdomain_Takeover_Prevention_Cheat_Sheet.md"
    title: "OWASP — Subdomain Takeover Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Verify custom domain ownership

## When it applies

A third-party service may associate an unverified domain with the wrong account.

## What to check

Require the provider’s ownership verification before activating a custom hostname.
