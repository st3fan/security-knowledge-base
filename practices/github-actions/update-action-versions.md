---
type: SecurityPractice
title: "Automate routine action version updates"
description: "Check that Dependabot tracks the workflow references the project uses."
tags: [github-actions, configuration, dependencies, supply-chain]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#keeping-the-actions-in-your-workflows-secure-and-up-to-date"
    title: "GitHub Docs — Secure use reference"
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#use-dependabot-to-protect-the-supply-chain"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#use-workflow-lockfiles"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/GitHub_Actions_Security_Cheat_Sheet.md"
    title: "OWASP — GitHub Actions Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Automate routine action version updates

## When it applies

Manual updates can leave actions and reusable workflows behind on maintenance fixes.

## What to check

Inspect the Dependabot configuration for the GitHub Actions ecosystem. In update
pull requests, check the selected release and any regenerated lockfile entries. An
untagged pin can advance beyond the latest release. Track local paths and
`docker://` references separately because Dependabot’s Actions updater skips them.
