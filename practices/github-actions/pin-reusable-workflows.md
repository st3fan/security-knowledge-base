---
type: SecurityPractice
title: "Pin external reusable workflow calls to full commit SHAs"
description: "Review job-level uses references independently of action pinning and lockfiles."
tags: [github-actions, dependencies, supply-chain]
sources:
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#pin-versions-of-actions"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/GitHub_Actions_Security_Cheat_Sheet.md"
    title: "OWASP — GitHub Actions Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Pin external reusable workflow calls to full commit SHAs

## When it applies

An external reusable workflow can change behind a branch or tag. Neither an action
lockfile nor the action pinning policy fixes the revision selected by the caller.

## What to check

Inspect `jobs.<job_id>.uses` for cross-repository calls. Verify the revision after
`@` is a full SHA from the approved workflow repository. Exclude local relative
paths from this check.
