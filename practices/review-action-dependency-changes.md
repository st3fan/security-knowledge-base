---
type: SecurityPractice
title: "Screen action changes in pull requests"
description: "Inspect the dependency diff for vulnerabilities introduced by workflow changes."
tags: [github-actions, dependencies, supply-chain]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#screening-actions-for-vulnerabilities-in-new-or-updated-workflows"
    title: "GitHub Docs — Secure use reference"
---

# Screen action changes in pull requests

## When it applies

Adding a workflow or changing a reference can introduce a known vulnerable version
before default-branch monitoring sees it.

## What to check

Inspect dependency review in the pull request or its automated review check. Match
added and changed actions to reported advisories. For an affected revision, choose a
fixed version or omit the dependency.
