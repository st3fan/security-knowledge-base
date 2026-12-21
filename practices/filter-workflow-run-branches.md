---
type: SecurityPractice
title: "Limit workflow_run to trusted source branches"
description: "Constrain which branches can start a privileged follow-up workflow."
tags: [github-actions, authorization, configuration]
sources:
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#secure-workflow-run-workflows"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Limit workflow_run to trusted source branches

## When it applies

A workflow name alone can match upstream runs on branches outside the intended
release path.

## What to check

Inspect `on.workflow_run.branches` and compare its patterns with the intended source
branches. Check that an unrelated branch cannot start the follow-up. Review [event
origin](verify-workflow-run-origin.md) independently.
