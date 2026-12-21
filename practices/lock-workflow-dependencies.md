---
type: SecurityPractice
title: "Lock workflow dependencies and their source repositories"
description: "Prefer a workflow lockfile that fixes direct and transitive actions to known commits."
tags: [github-actions, dependencies, supply-chain]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#using-third-party-actions"
    title: "GitHub Docs — Secure use reference"
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#use-workflow-lockfiles"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/GitHub_Actions_Security_Cheat_Sheet.md"
    title: "OWASP — GitHub Actions Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Lock workflow dependencies and their source repositories

## When it applies

A reviewed action can pull in other actions whose revisions change independently.

## What to check

Compare the direct and transitive actions with the workflow lockfile. Verify that
each resolves to a reviewed commit and that the runner checks the repository
identity. If locking is unavailable, check [commit pins](pin-action-commits.md). The
lockfile does not pin [job-level workflow calls](pin-reusable-workflows.md).
