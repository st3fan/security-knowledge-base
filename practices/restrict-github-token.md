---
type: SecurityPractice
title: "Grant GITHUB_TOKEN permissions per job"
description: "Keep the default token limited to reading contents and justify any extra job permissions."
tags: [github-actions, authorization, configuration]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#use-secrets-for-sensitive-information"
    title: "GitHub Docs — Secure use reference"
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#implement-least-privilege-for-workflow-permissions"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/GitHub_Actions_Security_Cheat_Sheet.md"
    title: "OWASP — GitHub Actions Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Grant GITHUB_TOKEN permissions per job

## When it applies

An action can use `github.token` even when the workflow passes no token input. Broad
defaults can give a build step unexpected write access.

## What to check

Start with a [restricted default](set-restricted-token-default.md) of at most
`contents: read`. Use `permissions: {}` at the top level to clear inherited grants.
Inspect `jobs.<job_id>.permissions` and trace each grant to a step in that job. Flag
workflow-wide write permissions, which also apply to newly added jobs.
