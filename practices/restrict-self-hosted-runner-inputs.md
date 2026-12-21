---
type: SecurityPractice
title: "Keep untrusted pull requests off self-hosted runners"
description: "Check who can run contributor code on persistent or ephemeral self-hosted machines."
tags: [github-actions, infrastructure, authorization, supply-chain]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#hardening-for-self-hosted-runners"
    title: "GitHub Docs — Secure use reference"
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#use-caution-with-public-repositories"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#secure-runners"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/GitHub_Actions_Security_Cheat_Sheet.md"
    title: "OWASP — GitHub Actions Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Keep untrusted pull requests off self-hosted runners

## When it applies

A contributor can leave changes on a runner that affect subsequent jobs. Environment
approvals protect selected secrets but cannot isolate the machine.

## What to check

Trace `runs-on` and runner group access. Use GitHub-hosted runners for public
repositories. Flag any self-hosted access, including single-job machines, because
code can reach shared resources during the job. In private and internal
repositories, account for readers who can fork and submit changes.
