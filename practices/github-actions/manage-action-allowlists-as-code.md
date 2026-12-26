---
type: SecurityPractice
title: "Review Actions allowlist changes as code"
description: "Keep a record of requests and approvals for new workflow dependencies."
tags: [github-actions, configuration, authorization, supply-chain]
sources:
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#restrict-allowed-actions"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Review Actions allowlist changes as code

## When it applies

Direct edits to a shared policy can silently expand the set of actions every team
may use.

## What to check

Look for a versioned policy managed through Terraform or the REST API. Compare the
deployed allowlist with the approved revision and trace newly allowed entries to
their review records.
