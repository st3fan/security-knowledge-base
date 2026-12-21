---
type: SecurityPractice
title: "Limit pull_request_target exceptions to specific files"
description: "Keep the public repository event block in place except for approved metadata workflows."
tags: [github-actions, authorization, configuration]
sources:
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#githubs-default-rule-for-public-repositories"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Limit pull_request_target exceptions to specific files

## When it applies

A policy that enables this event across a public repository can grant future
workflows access to the base repository’s privileges.

## What to check

Review policy insights and effective event rules. Move routine checks to
`pull_request` and allow only named files with a documented [privileged metadata
task](justify-privileged-triggers.md). Private and internal repositories need their
own review because the public default does not apply.
