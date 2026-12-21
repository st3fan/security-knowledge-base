---
type: SecurityPractice
title: "Inspect workflow changes before approving held runs"
description: "Review the revision a held run will execute before releasing it."
tags: [github-actions, authorization, supply-chain]
sources:
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#use-caution-with-public-repositories"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Inspect workflow changes before approving held runs

## When it applies

GitHub.com can hold suspicious runs in public repositories. Approving a run without
reviewing its changes defeats that safeguard.

## What to check

Examine the workflow diff at the revision awaiting approval and identify what code
the changed steps will execute. Do not rely on this automatic hold on GitHub
Enterprise Server.
