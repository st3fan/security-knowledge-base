---
type: SecurityPractice
title: "Check publisher trust for tag-based action references"
description: "Assess the publisher when an unlocked dependency still uses a tag."
tags: [github-actions, dependencies, supply-chain]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#using-third-party-actions"
    title: "GitHub Docs — Secure use reference"
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#pinning-actions-based-on-a-version-tag"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Check publisher trust for tag-based action references

## When it applies

A mutable release tag can move or disappear if the publisher account or repository
is compromised.

## What to check

Identify who controls each tagged dependency. Marketplace verification establishes
publisher identity but says nothing about the code’s safety. Check that the tag
resolves to a reviewed commit through a [lockfile](lock-workflow-dependencies.md),
or use a [full commit pin](pin-action-commits.md).
