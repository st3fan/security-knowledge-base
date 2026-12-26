---
type: SecurityPractice
title: "Check container image pins inside actions"
description: "Verify the image selected by a pinned action cannot drift."
tags: [github-actions, dependencies, infrastructure, supply-chain]
sources:
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#avoid-actions-with-mutable-dependencies"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Check container image pins inside actions

## When it applies

An action’s commit can stay fixed while a container tag such as `latest` resolves to
a different image.

## What to check

Inspect the action manifest and container build instructions. Trace image references
to immutable digests and flag image selection that still depends on a mutable tag.
