---
type: SecurityPractice
title: "Publish a security advisory when the action fix ships"
description: "Tell downstream projects which versions need an update."
tags: [github-actions, supply-chain, dependencies]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#protecting-actions-youve-created"
    title: "GitHub Docs — Secure use reference"
---

# Publish a security advisory when the action fix ships

## When it applies

Consumers may miss the security impact of a routine-looking action release.

## What to check

After releasing the patch, verify that maintainers publish the repository advisory
and identify the affected versions and the release containing the fix.
