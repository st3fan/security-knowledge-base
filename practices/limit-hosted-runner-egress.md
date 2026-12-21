---
type: SecurityPractice
title: "Restrict outbound connections from GitHub-hosted runners"
description: "Use externally enforced destination rules where hosted runner controls are available."
tags: [github-actions, networking, infrastructure, secrets]
sources:
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#secure-runners"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/GitHub_Actions_Security_Cheat_Sheet.md"
    title: "OWASP — GitHub Actions Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Restrict outbound connections from GitHub-hosted runners

## When it applies

A hosted job can contact arbitrary Internet destinations by default. A compromised
step could send credentials outside the organization.

## What to check

Identify the endpoints required by the job. Where available, evaluate GitHub’s
hosted runner egress firewall and compare its allowlist with those endpoints. Verify
enforcement occurs outside the VM. Record any unrestricted outbound access that
remains.
