---
type: SecurityPractice
title: "Keep untrusted checkouts out of privileged workflows"
description: "Verify the repository and revision selected by each privileged checkout."
tags: [github-actions, authorization, supply-chain]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#mitigating-the-risks-of-untrusted-code-checkout"
    title: "GitHub Docs — Secure use reference"
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#avoid-pull-request-target"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#secure-workflow-run-workflows"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Keep untrusted checkouts out of privileged workflows

## When it applies

A `pull_request_target` or `workflow_run` job can give code from a fork access to
privileged resources, including a shared cache.

## What to check

Trace the effective `repository` and `ref` for every checkout, including indirect
ones. Flag untrusted checkouts in privileged jobs. Inspect any
`allow-unsafe-pr-checkout: true` override and verify no subsequent step executes the
fetched content. Never run pull request code with secrets or write access.
