---
type: SecurityPractice
title: "Keep self-hosted runner software current"
description: "Track the runner versions actually deployed across the fleet."
tags: [github-actions, infrastructure, dependencies]
sources:
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#secure-runners"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Keep self-hosted runner software current

## When it applies

An outdated runner can miss fixes and may be unable to register or accept work when
GitHub enforces a minimum version.

## What to check

Compare the versions on active runners and in provisioning images with the supported
versions for the deployment. Check that newly provisioned machines receive the
update as well as existing hosts.
