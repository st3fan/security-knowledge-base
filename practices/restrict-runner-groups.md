---
type: SecurityPractice
title: "Separate self-hosted runners by repository trust"
description: "Restrict runner group access to the organizations and repositories that need it."
tags: [github-actions, infrastructure, authorization]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#hardening-for-self-hosted-runners"
    title: "GitHub Docs — Secure use reference"
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#secure-runners"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Separate self-hosted runners by repository trust

## When it applies

A machine shared across projects can carry changes from a less trusted job into a
sensitive build.

## What to check

Compare each group’s allowed organizations, repositories and workflow files with the
jobs that need the machines. Check whether a less trusted workflow can schedule work
on the same machines as a deployment workflow.
