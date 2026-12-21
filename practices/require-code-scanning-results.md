---
type: SecurityPractice
title: "Require code scanning results before merge"
description: "Enforce the repository’s scanning criteria in the target branch ruleset."
tags: [github-actions, configuration, supply-chain]
sources:
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#configure-repository-rules"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Require code scanning results before merge

## When it applies

Running an analysis only reports findings unless the merge rule acts on them.

## What to check

Inspect the ruleset’s required scanning tools and thresholds. Verify that a missing
required analysis or a finding above the allowed threshold prevents merge. Check
[workflow analysis coverage](scan-workflows-with-codeql.md) separately.
