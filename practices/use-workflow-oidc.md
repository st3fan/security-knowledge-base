---
type: SecurityPractice
title: "Use OIDC for workflow access to cloud services"
description: "Obtain short-lived credentials for the job through OpenID Connect."
tags: [github-actions, authentication, secrets, infrastructure]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#authenticating-to-your-cloud-provider"
    title: "GitHub Docs — Secure use reference"
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#use-openid-connect-oidc-for-authentication"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Use OIDC for workflow access to cloud services

## When it applies

A workflow that signs in to a compatible cloud service or HashiCorp Vault with a
stored key leaves a reusable credential in GitHub.

## What to check

Inspect the login step and provider configuration. Check that the job exchanges its
OIDC identity for temporary access scoped to the resources it uses. Flag remaining
static keys for the same operation. For deployments, inspect the [subject
conditions](scope-oidc-subjects.md).
