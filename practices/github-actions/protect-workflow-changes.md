---
type: SecurityPractice
title: "Require code owner review for workflow changes"
description: "Route changes under .github/workflows/ to designated reviewers."
tags: [github-actions, authorization, configuration, supply-chain]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#using-codeowners-to-monitor-changes"
    title: "GitHub Docs — Secure use reference"
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/GitHub_Actions_Security_Cheat_Sheet.md"
    title: "OWASP — GitHub Actions Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Workload_Identity_Federation_Cheat_Sheet.md"
    title: "OWASP — Workload Identity Federation Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Require code owner review for workflow changes

## When it applies

Editing a workflow can change which code runs with repository credentials.

## What to check

Check that `CODEOWNERS` covers the workflow paths. Verify on a representative pull
request that the applicable branch rules require approval from a matching owner
before merge.
