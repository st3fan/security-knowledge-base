---
type: SecurityPractice
title: "Enforce action pinning through policy"
description: "Make immutable action selection an enforced setting across the intended repositories."
tags: [github-actions, dependencies, configuration, supply-chain]
sources:
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#pin-versions-of-actions"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Enforce action pinning through policy

## When it applies

A contributor can introduce a floating action reference even if all current
workflows use full SHAs.

## What to check

Inspect the enterprise, organization or repository Actions policy for full-length
SHA enforcement. Verify that an unlocked tag fails the policy. A covered lockfile
can satisfy the check. Review [job-level calls](pin-reusable-workflows.md)
separately.
