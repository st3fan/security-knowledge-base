---
type: SecurityPractice
title: "Reserve privileged workflow triggers for jobs that need them"
description: "Check why a workflow needs pull_request_target or workflow_run."
tags: [github-actions, authorization, configuration]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#mitigating-the-risks-of-untrusted-code-checkout"
    title: "GitHub Docs — Secure use reference"
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#when-pull-request-target-is-appropriate"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#avoid-pull-request-target"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Reserve privileged workflow triggers for jobs that need them

## When it applies

These events can give jobs access to the default branch cache, secrets or write
privileges. Routine pull request checks rarely need that access.

## What to check

Use `pull_request` for ordinary checks. Reserve `pull_request_target` for operations
on pull request metadata that require elevated access, such as applying labels. When
a separate privileged follow-up is necessary, prefer `workflow_run` and keep
untrusted work in the earlier workflow.
