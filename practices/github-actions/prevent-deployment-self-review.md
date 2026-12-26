---
type: SecurityPractice
title: "Prevent deployment initiators from approving their own runs"
description: "Require an independent reviewer for sensitive deployments."
tags: [github-actions, authorization, configuration]
sources:
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#protect-deployments-with-environments"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Prevent deployment initiators from approving their own runs

## When it applies

A required reviewer can also be the actor who requested a deployment, leaving only
one person involved.

## What to check

Check the environment’s self-review prevention setting. Verify that a user who
starts the deployment cannot approve that run even when listed as a reviewer.
