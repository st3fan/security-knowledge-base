---
type: SecurityPractice
title: "Match the full OIDC subject for deployments"
description: "Restrict deployment credentials to the intended repository and environment."
tags: [github-actions, authentication, authorization, infrastructure]
sources:
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#configuring-trust-relationships-with-specific-claims"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Workload_Identity_Federation_Cheat_Sheet.md"
    title: "OWASP — Workload Identity Federation Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Match the full OIDC subject for deployments

## When it applies

A provider that trusts every job in a repository can issue deployment credentials to
a job that skipped the environment’s protections.

## What to check

Compare the provider’s `sub` condition with the complete subject emitted by the
protected job. Prefer an exact match. Check that a different repository or a job
outside the intended environment fails the condition.
