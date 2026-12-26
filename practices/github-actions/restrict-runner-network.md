---
type: SecurityPractice
title: "Limit network access from self-hosted runners"
description: "Check whether jobs can reach sensitive services through the runner network."
tags: [github-actions, networking, infrastructure, authorization]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#hardening-for-self-hosted-runners"
    title: "GitHub Docs — Secure use reference"
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#secure-runners"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Limit network access from self-hosted runners

## When it applies

Workflow code can use the host’s network position to reach internal endpoints or
cloud instance metadata.

## What to check

Compare outbound network rules with the destinations each job needs. Restrict
unnecessary access to cloud metadata, internal services and external hosts. For
GitHub-hosted jobs, review the [hosted runner
controls](limit-hosted-runner-egress.md).
