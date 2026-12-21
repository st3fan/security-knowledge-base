---
type: SecurityPractice
title: "Require approval before releasing sensitive environment secrets"
description: "Use environment reviewers to gate jobs that need protected credentials."
tags: [github-actions, secrets, authorization, configuration]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#use-secrets-for-sensitive-information"
    title: "GitHub Docs — Secure use reference"
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#protect-deployments-with-environments"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#inventory-and-reduce-remaining-secrets"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Require approval before releasing sensitive environment secrets

## When it applies

A deployment job may gain access to sensitive secrets as soon as it starts.

## What to check

Verify each sensitive job names the protected environment and the environment
requires reviewers. Confirm the job waits for approval before it starts or receives
secrets. Check [credential scope](scope-deployment-credentials.md) separately.
