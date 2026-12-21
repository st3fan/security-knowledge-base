---
type: SecurityPractice
title: "Extract upstream artifacts outside the checkout"
description: "Keep downloaded files separate from scripts and configuration in the working tree."
tags: [github-actions, file-handling, supply-chain]
sources:
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#secure-workflow-run-workflows"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Extract upstream artifacts outside the checkout

## When it applies

An upstream artifact can replace files that a privileged follow-up expects to come
from the repository.

## What to check

Inspect the download and extraction paths in `workflow_run`. Use a dedicated
directory under `$RUNNER_TEMP` and [validate the
contents](review-workflow-artifacts.md) before moving any file into the workspace.
