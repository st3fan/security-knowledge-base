---
type: SecurityPractice
title: "Manage workflow execution rules as code"
description: "Keep actor and event protections consistent across repositories with versioned rules."
tags: [github-actions, authorization, configuration]
sources:
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#control-who-and-what-can-trigger-workflows"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Manage workflow execution rules as code

## When it applies

Teams that configure workflow protections by hand can lose track of exceptions
across the enterprise, organization and repository settings.

## What to check

Compare the versioned actor and event rules with the policies returned by the
GitHub REST API. Verify that the automation applies each rule at the intended
scope and that file-specific exceptions match the reviewed configuration.
