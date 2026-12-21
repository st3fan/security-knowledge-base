---
type: SecurityPractice
title: "Use just-in-time registration for single-job runners"
description: "Ensure that a self-hosted runner registration accepts at most one job."
tags: [github-actions, infrastructure, configuration]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#hardening-for-self-hosted-runners"
    title: "GitHub Docs — Secure use reference"
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#secure-runners"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Use just-in-time registration for single-job runners

## When it applies

A cleanup script that destroys an ordinary runner after a job can leave time for
another assignment.

## What to check

Prefer GitHub-hosted runners. If self-hosting is necessary, verify each registration
accepts only one job. For just-in-time runners, check that provisioning passes the
API-issued configuration through `--jitconfig` and verify automatic removal after
the job. Review [host cleanup](reset-jit-runner-hosts.md) separately.
