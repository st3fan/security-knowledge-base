---
type: SecurityPractice
title: "Review uses of repository ruleset bypass"
description: "Reconcile bypass events with expected emergency changes."
tags: [github-actions, authorization, logging]
sources:
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#configure-repository-rules"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Review uses of repository ruleset bypass

## When it applies

Even a narrowly assigned exception can be used to merge an unreviewed change.

## What to check

Inspect audit records for overrides. Match each actor, affected repository and event
time to the corresponding emergency change. Investigate uses that lack an
explanation.
