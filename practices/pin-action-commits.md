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
---

# Pin unlocked actions to full commit IDs

## When it applies

A branch or mutable release tag can point to different code after review.

## What to check

Check external step-level `uses` references outside lockfile coverage for a full
commit SHA. Verify the commit belongs to the intended upstream repository. A commit
found only in a fork is insufficient. Check
[reusable workflow calls](pin-reusable-workflows.md) independently.
