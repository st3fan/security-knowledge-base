---
type: SecurityPractice
title: "Include Actions workflows in CodeQL analysis"
description: "Verify that code scanning actually analyzes workflow YAML."
tags: [github-actions, configuration, injection, supply-chain]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#good-practices"
    title: "GitHub Docs — Secure use reference"
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#using-workflow-templates-for-code-scanning"
    title: "GitHub Docs — Secure use reference"
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#avoid-workflow-injection"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/GitHub_Actions_Security_Cheat_Sheet.md"
    title: "OWASP — GitHub Actions Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Include Actions workflows in CodeQL analysis

## When it applies

A repository can scan application code while leaving unsafe workflow patterns
unchecked.

## What to check

Inspect the default setup or the scanning workflow for GitHub Actions language
coverage. Check a recent analysis for workflow files. A passing application scan
alone gives no evidence of YAML coverage. Check [merge
enforcement](require-code-scanning-results.md) separately.
