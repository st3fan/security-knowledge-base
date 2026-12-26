---
type: SecurityPractice
title: "Pin unlocked actions to full commit IDs"
description: "Use immutable revisions when a workflow dependency lockfile is unavailable."
tags: [github-actions, dependencies, supply-chain]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#using-third-party-actions"
    title: "GitHub Docs — Secure use reference"
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#pin-versions-of-actions"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/GitHub_Actions_Security_Cheat_Sheet.md"
    title: "OWASP — GitHub Actions Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Pin unlocked actions to full commit IDs

## When it applies

A branch or mutable release tag can point to different code after review.

## What to check

Check external step-level `uses` references outside lockfile coverage for a full
commit SHA. Verify the commit belongs to the intended upstream repository. A commit
found only in a fork is insufficient. Check
[reusable workflow calls](pin-reusable-workflows.md) independently.
