---
type: SecurityPractice
title: "Disable administrator bypass of deployment protections"
description: "Ensure sensitive environment rules apply to administrators."
tags: [github-actions, authorization, configuration]
sources:
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#protect-deployments-with-environments"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Disable administrator bypass of deployment protections

## When it applies

An administrator override can release a deployment while its protection checks are
still pending.

## What to check

Inspect each sensitive environment’s protection settings. Confirm administrators
cannot skip configured rules to start a waiting deployment.
