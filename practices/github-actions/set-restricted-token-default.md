---
type: SecurityPractice
title: "Set a restricted default for GITHUB_TOKEN"
description: "Prevent permissive inherited token defaults across repositories."
tags: [github-actions, authorization, configuration]
sources:
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#implement-least-privilege-for-workflow-permissions"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/GitHub_Actions_Security_Cheat_Sheet.md"
    title: "OWASP — GitHub Actions Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Set a restricted default for GITHUB_TOKEN

## When it applies

Default grants can vary with the age of an organization. A job without its own
permissions can inherit write access.

## What to check

Check the enterprise Actions settings where available and enforce a read-only
default there. Verify the effective organization and repository settings, then
review [individual job grants](restrict-github-token.md).
