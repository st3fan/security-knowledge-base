---
type: SecurityPractice
title: "Bind deployment credentials to the protected environment"
description: "Prevent jobs outside the environment from acquiring the same deployment access."
tags: [github-actions, secrets, authorization]
sources:
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#protect-deployments-with-environments"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Bind deployment credentials to the protected environment

## When it applies

An approval gate can be bypassed if a repository or organization secret grants
equivalent deployment privileges.

## What to check

Trace each deployment login to its credential source. Require an environment secret
or [environment-scoped OIDC trust](scope-oidc-subjects.md). Look for broader copies
of the same credentials that other jobs can use.
