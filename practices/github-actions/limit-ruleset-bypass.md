---
type: SecurityPractice
title: "Reserve repository ruleset bypass for emergencies"
description: "Limit which actors can skip review and validation requirements."
tags: [github-actions, authorization, configuration]
sources:
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#configure-repository-rules"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Reserve repository ruleset bypass for emergencies

## When it applies

A broad exception can make otherwise mandatory checks optional for everyday changes.

## What to check

Review the effective bypass list for each protected branch. Match every eligible
team, role and automation identity to an emergency responsibility. Flag routine
contributors with unrestricted bypass.
