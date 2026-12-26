---
type: SecurityPractice
title: "Verify external code downloaded by actions"
description: "Require verification before running binaries or scripts fetched at runtime."
tags: [github-actions, dependencies, supply-chain]
sources:
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#avoid-actions-with-mutable-dependencies"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Verify external code downloaded by actions

## When it applies

An upstream download can change without any change to the action’s pinned source.

## What to check

Follow downloads in setup and entry point scripts. Locate the verification step
before execution and check that a failed verification stops the job. Flag downloaded
code that runs without a trusted integrity check.
