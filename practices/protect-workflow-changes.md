---
type: SecurityPractice
title: "Require code owner review for workflow changes"
description: "Route changes under .github/workflows/ to designated reviewers."
tags: [github-actions, authorization, configuration, supply-chain]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#using-codeowners-to-monitor-changes"
    title: "GitHub Docs — Secure use reference"
---

# Require code owner review for workflow changes

## When it applies

Editing a workflow can change which code runs with repository credentials.

## What to check

Check that `CODEOWNERS` covers the workflow paths. Verify on a representative pull
request that the applicable branch rules require approval from a matching owner
before merge.
