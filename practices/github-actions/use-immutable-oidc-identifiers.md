---
type: SecurityPractice
title: "Use immutable repository identifiers in OIDC subjects"
description: "Bind trust to stable owner and repository IDs so a reused name cannot inherit access."
tags: [github-actions, authentication, authorization, configuration]
sources:
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#configuring-trust-relationships-with-specific-claims"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Use immutable repository identifiers in OIDC subjects

## When it applies

An OIDC policy based only on names can continue matching after ownership or
repository identity changes.

## What to check

Inspect the actual `sub` format for both owner and repository IDs. GitHub Enterprise
Cloud uses immutable subjects by default for repositories created after July 15,
2026. Check the opt-in setting on older repositories. Coordinate the change with
provider policies and remove obsolete name-only matches.
