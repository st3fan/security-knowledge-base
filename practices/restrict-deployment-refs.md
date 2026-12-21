---
type: SecurityPractice
title: "Restrict deployment branches and tags"
description: "Allow only approved release references to target sensitive environments."
tags: [github-actions, authorization, configuration, supply-chain]
sources:
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#protect-deployments-with-environments"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Workload_Identity_Federation_Cheat_Sheet.md"
    title: "OWASP — Workload Identity Federation Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Restrict deployment branches and tags

## When it applies

A deployment job can name the production environment from an unintended branch or
tag.

## What to check

Compare the environment’s branch and tag rules with the release process. Limit
deployment to protected branches or explicit patterns such as `main` and
`releases/*`. Check that a feature branch cannot qualify.
