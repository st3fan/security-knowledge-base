---
type: SecurityPractice
title: "Limit who can start sensitive workflows"
description: "Use file-specific actor rules to distinguish deployment operators from contributors."
tags: [github-actions, authorization, configuration]
sources:
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#control-who-and-what-can-trigger-workflows"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Limit who can start sensitive workflows

## When it applies

Repository write access can let a contributor start workflows beyond the CI tasks
they need.

## What to check

Compare actor rules for each sensitive workflow file with its intended operators.
For example, verify that a contributor can start ordinary CI but only the deployment
team can start the deployment workflow.
