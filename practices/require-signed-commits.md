---
type: SecurityPractice
title: "Require verified commit signatures"
description: "Enforce signature verification for commits entering protected branches."
tags: [github-actions, authentication, supply-chain, configuration]
sources:
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#configure-repository-rules"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Require verified commit signatures

## When it applies

Author metadata alone provides little assurance about who signed a workflow change.

## What to check

Inspect the ruleset for the destination branch. Verify that the signed commit rule
is enforced and that unsigned changes cannot enter through the normal merge path.
