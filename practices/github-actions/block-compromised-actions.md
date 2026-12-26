---
type: SecurityPractice
title: "Block compromised actions centrally"
description: "Use a policy exclusion to stop affected versions across repositories."
tags: [github-actions, configuration, supply-chain, dependencies]
sources:
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#restrict-allowed-actions"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Block compromised actions centrally

## When it applies

An action may remain reachable through many callers or a broad allow rule after a
compromise is reported.

## What to check

Check the effective policy for a `!` exclusion targeting the affected action or
revision. Confirm the block covers the affected repositories and overrides matching
allow entries.
