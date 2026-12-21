---
type: SecurityPractice
title: "Run OpenSSF Scorecard on workflow changes"
description: "Use automated checks to surface workflow supply chain risks during review."
tags: [github-actions, supply-chain, dependencies, configuration]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#using-openssf-scorecards-to-secure-workflow-dependencies"
    title: "GitHub Docs — Secure use reference"
---

# Run OpenSSF Scorecard on workflow changes

## When it applies

New dependencies and permissions can weaken a workflow even when its build still
succeeds.

## What to check

Check for Scorecard runs on repository changes and results visible to reviewers.
Inspect findings about mutable action references, excess token grants and unsafe
script inputs.
