---
type: SecurityPractice
title: "Stage lockfile enforcement across reusable workflow repositories"
description: "Check readiness of both callers and callees before requiring lockfiles."
tags: [github-actions, dependencies, supply-chain, configuration]
sources:
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#use-workflow-lockfiles"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Stage lockfile enforcement across reusable workflow repositories

## When it applies

A caller can be blocked when a reusable workflow’s source repository lacks its own
lockfile, even if the call uses a full SHA.

## What to check

Follow reusable workflow calls to their source repositories. Generate and verify the
necessary locks with `gh actions-lock` in each repository before enabling the
requirement in stages. Keep [SHA enforcement](enforce-action-pinning.md) enabled.
