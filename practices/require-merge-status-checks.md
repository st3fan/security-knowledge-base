---
type: SecurityPractice
title: "Require successful status checks before merge"
description: "Make the project’s automated checks mandatory on protected branches."
tags: [github-actions, configuration, supply-chain]
sources:
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#configure-repository-rules"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Require successful status checks before merge

## When it applies

A workflow can report a failure while the pull request remains mergeable.

## What to check

Compare the checks produced by CI with the required checks in the target branch
ruleset. Verify that a failed or missing required check prevents a normal merge.
