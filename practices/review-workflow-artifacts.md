---
type: SecurityPractice
title: "Treat upstream workflow artifacts as untrusted input"
description: "Trace downloaded artifacts across the workflow_run privilege boundary."
tags: [github-actions, input-validation, file-handling, supply-chain]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#mitigating-the-risks-of-untrusted-code-checkout"
    title: "GitHub Docs — Secure use reference"
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#secure-workflow-run-workflows"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/GitHub_Actions_Security_Cheat_Sheet.md"
    title: "OWASP — GitHub Actions Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Treat upstream workflow artifacts as untrusted input

## When it applies

An earlier workflow may have packaged contributor-controlled files. A privileged
follow-up can give those files influence over a release or another sensitive
operation.

## What to check

Treat files from the triggering workflow as untrusted, even after a successful run.
Identify who controls the contents. Trace downloads to each consumer and verify that
the job checks the expected format and allowed values before use. Review
[extraction paths](isolate-workflow-artifacts.md) separately.
