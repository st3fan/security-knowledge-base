---
type: SecurityPractice
title: "Require human review before merging to the default branch"
description: "Protect the default branch with a pull request and human approval rule."
tags: [github-actions, authorization, configuration]
sources:
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#configure-repository-rules"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/GitHub_Actions_Security_Cheat_Sheet.md"
    title: "OWASP — GitHub Actions Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Require human review before merging to the default branch

## When it applies

Direct pushes or automated approvals can let changes to executable workflows bypass
human review.

## What to check

Inspect the effective ruleset on the default branch. Confirm it requires a pull
request and human approvals. Compare the count with the project’s review policy. Two
reviewers are one example for sensitive repositories.
