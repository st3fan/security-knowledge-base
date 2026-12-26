---
type: SecurityPractice
title: "Verify release immutability on every tag update"
description: "Confirm each new tag still has the immutability protection relied on by the workflow."
tags: [github-actions, dependencies, supply-chain]
sources:
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#pin-versions-of-actions"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Verify release immutability on every tag update

## When it applies

An upstream maintainer can change release settings. An earlier immutable release
says nothing about a later one.

## What to check

When relying on a release tag for immutability, check the specific new release in
the upstream repository. If its protection is uncertain, use a reviewed [commit
pin](pin-action-commits.md) or [workflow lockfile](lock-workflow-dependencies.md).
