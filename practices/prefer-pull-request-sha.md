---
type: SecurityPractice
title: "Use the pull request commit ID when selecting a revision"
description: "Avoid contributor-controlled branch names in executable contexts."
tags: [github-actions, injection, input-validation]
sources:
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#key-design-strategies"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Use the pull request commit ID when selecting a revision

## When it applies

An author controls the text of a pull request’s head branch. Using it to build a
command introduces unnecessary input.

## What to check

Where the step only needs a revision, use `github.event.pull_request.head.sha`. If
it needs `head.ref`, [pass the name through the
environment](isolate-shell-inputs.md). A commit ID does not make untrusted code safe
to run.
