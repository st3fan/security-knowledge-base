---
type: SecurityPractice
title: "Enable security updates for vulnerable actions"
description: "Use Dependabot to propose the smallest supported update that fixes a reported vulnerability."
tags: [github-actions, configuration, dependencies, supply-chain]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#keeping-the-actions-in-your-workflows-secure-and-up-to-date"
    title: "GitHub Docs — Secure use reference"
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#use-dependabot-to-protect-the-supply-chain"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Enable security updates for vulnerable actions

## When it applies

An alert can remain unresolved even when a patched action is available.

## What to check

Check whether security updates are enabled for eligible dependencies. For a reported
issue, inspect the proposed pull request and verify the new reference includes the
fix. Track uncovered references separately.
