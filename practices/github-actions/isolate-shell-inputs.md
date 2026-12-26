---
type: SecurityPractice
title: "Pass event values through the step environment"
description: "Keep untrusted expressions out of inline shell source."
tags: [github-actions, injection, input-validation]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#use-an-intermediate-environment-variable"
    title: "GitHub Docs — Secure use reference"
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#avoid-workflow-injection"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/GitHub_Actions_Security_Cheat_Sheet.md"
    title: "OWASP — GitHub Actions Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Pass event values through the step environment

## When it applies

GitHub evaluates expressions inside `run` before the shell parses the script. Quotes
around an expression in that script cannot reliably contain contributor input.

## What to check

Look for expressions containing issue titles, pull request bodies or branch names
inside `run`. Move untrusted values to step-level `env` and read them in a fixed
script. For example, assign a pull request title to `TITLE` and read `"$TITLE"` in
Bash.
