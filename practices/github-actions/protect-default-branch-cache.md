---
type: SecurityPractice
title: "Keep default branch caches read-only for untrusted triggers"
description: "Allow only trusted runs to populate caches used by the default branch."
tags: [github-actions, authorization, supply-chain, configuration]
sources:
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#githubs-default-rule-for-public-repositories"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Keep default branch caches read-only for untrusted triggers

## When it applies

A privileged job may restore cache entries influenced by a contributor if an
untrusted run can write them.

## What to check

Inspect `cache-mode` overrides on untrusted events, including `pull_request_target`.
Keep the read-only behavior for default branch caches and trace cache writes to a
trusted trigger such as a push to a protected branch.
