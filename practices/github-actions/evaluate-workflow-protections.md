---
type: SecurityPractice
title: "Evaluate workflow execution rules before enforcement"
description: "Use policy insights to identify legitimate runs a proposed rule would block."
tags: [github-actions, configuration, authorization, logging]
sources:
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#control-who-and-what-can-trigger-workflows"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Evaluate workflow execution rules before enforcement

## When it applies

An overly broad actor or event restriction can stop essential workflows. An
evaluation-only policy leaves prohibited starts possible.

## What to check

On GitHub Enterprise Cloud, test the proposed policy in evaluate mode. Review
affected files and actors in policy insights, refine exceptions and confirm the
final rule is enforced.
