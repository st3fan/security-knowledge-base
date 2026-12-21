---
type: SecurityPractice
title: "Require successful status checks before merge"
description: "Make the project’s automated checks mandatory on protected branches."
tags: [github-actions, configuration, supply-chain]
sources:
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#configure-repository-rules"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/GitHub_Actions_Security_Cheat_Sheet.md"
    title: "OWASP — GitHub Actions Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Require successful status checks before merge

## When it applies

A workflow can report a failure while the pull request remains mergeable.

## What to check

Compare the checks produced by CI with the required checks in the target branch
ruleset. Verify that a failed or missing required check prevents a normal merge.
