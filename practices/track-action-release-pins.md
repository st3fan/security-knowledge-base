---
type: SecurityPractice
title: "Tie action commit pins to upstream releases"
description: "Keep an auditable mapping from each action SHA to the release it represents."
tags: [github-actions, dependencies, supply-chain]
sources:
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#pin-versions-of-actions"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Tie action commit pins to upstream releases

## When it applies

A full SHA can identify an arbitrary development commit. An incorrect version
comment can mislead the next reviewer.

## What to check

Resolve the official release tag and compare its commit with the full SHA in `uses`.
Check the version comment on the same line and update it with the pin so Dependabot
changes are easy to review.
