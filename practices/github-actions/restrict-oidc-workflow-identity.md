---
type: SecurityPractice
title: "Restrict OIDC access to approved reusable workflows"
description: "Check the workflow path and revision that the identity provider trusts."
tags: [github-actions, authentication, authorization, infrastructure]
sources:
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#scaling-with-reusable-workflows"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#configuring-trust-relationships-with-specific-claims"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Workload_Identity_Federation_Cheat_Sheet.md"
    title: "OWASP — Workload Identity Federation Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Restrict OIDC access to approved reusable workflows

## When it applies

Several workflows in an authorized repository can request tokens even though only
the shared deployment workflow should obtain credentials.

## What to check

Compare `job_workflow_ref` with the approved reusable workflow’s repository, file
path and commit SHA. Where the provider cannot match that claim directly, include
the workflow identity in a customized `sub` and require it in the trust policy.
