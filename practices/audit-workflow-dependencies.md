---
type: SecurityPractice
title: "Review the code of third-party actions and workflows"
description: "Inspect the implementation selected by each external workflow reference."
tags: [github-actions, dependencies, supply-chain, secrets]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#using-third-party-actions"
    title: "GitHub Docs — Secure use reference"
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#use-workflow-lockfiles"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Review the code of third-party actions and workflows

## When it applies

A locked or pinned revision can still mishandle repository data or credentials.

## What to check

Before locking an action, open the selected revision and trace its entry point,
called scripts and nested actions. Check what they read from the workspace, what
they log and where they transmit data. Apply the same review to reusable workflows.
