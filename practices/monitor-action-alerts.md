---
type: SecurityPractice
title: "Enable Dependabot alerts for supported action versions"
description: "Check which action references receive vulnerability notifications."
tags: [github-actions, dependencies, supply-chain, configuration]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#monitoring-the-actions-in-your-workflows"
    title: "GitHub Docs — Secure use reference"
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#use-dependabot-to-protect-the-supply-chain"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Enable Dependabot alerts for supported action versions

## When it applies

Dependabot monitors the default branch for vulnerable semantic versions. SHA-pinned
actions fall outside this alert coverage.

## What to check

Verify alerts are enabled and inspect outstanding findings. Identify commit pins
that need [separate advisory checks](check-action-advisories.md). Dependabot can
propose routine version updates for those pins even when vulnerability alerts are
unavailable.
