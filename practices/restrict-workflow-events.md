---
type: SecurityPractice
title: "Limit which events can start sensitive workflows"
description: "Check execution policy against each workflow’s intended triggers."
tags: [github-actions, authorization, configuration]
sources:
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#control-who-and-what-can-trigger-workflows"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Limit which events can start sensitive workflows

## When it applies

Adding a new trigger such as `workflow_dispatch` can expose an existing privileged
job through a new entry point.

## What to check

Compare the workflow’s `on` declaration with the effective event allowlist.
Establish a baseline at enterprise scope and narrow it for organizations,
repositories or specific files where needed.
