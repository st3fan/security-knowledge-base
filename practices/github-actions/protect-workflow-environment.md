---
type: SecurityPractice
title: "Keep untrusted data out of GITHUB_ENV"
description: "Prevent upstream output from defining environment variables for later steps."
tags: [github-actions, injection, input-validation]
sources:
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#secure-workflow-run-workflows"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Keep untrusted data out of GITHUB_ENV

## When it applies

A value exported through `$GITHUB_ENV` persists across steps in the job. A
contributor-controlled value can change how later tools behave.

## What to check

Trace writes to `$GITHUB_ENV` back to their inputs, including downloaded artifacts
and upstream output. Flag untrusted assignments. Keep external values local to the
step that validates or consumes them.
