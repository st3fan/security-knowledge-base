---
type: SecurityPractice
title: "Restrict pull request creation and approval by workflows"
description: "Review the Actions setting that permits automated pull requests and approvals."
tags: [github-actions, authorization, configuration]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#preventing-github-actions-from-creating-or-approving-pull-requests"
    title: "GitHub Docs — Secure use reference"
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#implement-least-privilege-for-workflow-permissions"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Restrict pull request creation and approval by workflows

## When it applies

Automation that can propose or approve changes may let code reach a protected branch
without meaningful review.

## What to check

Verify the effective organization and repository settings disable pull request
creation and approval by `GITHUB_TOKEN`. Check that [required human
review](require-human-merge-review.md) remains independent of any automation.
