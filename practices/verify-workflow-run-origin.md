---
type: SecurityPractice
title: "Check the original event before privileged workflow_run jobs"
description: "Reject upstream pull request runs before performing sensitive follow-up work."
tags: [github-actions, authorization, input-validation]
sources:
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#secure-workflow-run-workflows"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Check the original event before privileged workflow_run jobs

## When it applies

A completed run may have processed a contributor’s pull request. Its completion
alone conveys no authorization to perform a deployment.

## What to check

Trace the condition guarding each sensitive job. Verify that it excludes pull
request origins, for example with
`github.event.workflow_run.event != 'pull_request'`. Check the upstream event field
even when the branch name matches.
