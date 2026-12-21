---
type: SecurityPractice
title: "Require approval for every external fork contributor"
description: "Ensure repeat contributors still need approval for fork pull request workflows."
tags: [github-actions, authorization, configuration]
sources:
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#use-caution-with-public-repositories"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/GitHub_Actions_Security_Cheat_Sheet.md"
    title: "OWASP — GitHub Actions Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Require approval for every external fork contributor

## When it applies

A harmless first contribution can qualify an outsider to run later changes under a
first-time-only policy.

## What to check

For public repositories accepting fork pull requests, inspect the effective approval
setting. Confirm it includes all external contributors and that a returning
contributor’s run still waits for review.
