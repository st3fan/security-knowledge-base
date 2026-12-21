---
type: SecurityPractice
title: "Identify downstream users of a vulnerable action"
description: "Use the dependents view to plan outreach for a reported issue."
tags: [github-actions, supply-chain, dependencies]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#protecting-actions-youve-created"
    title: "GitHub Docs — Secure use reference"
---

# Identify downstream users of a vulnerable action

## When it applies

Projects that consume a published action may continue using an affected revision
after maintainers release a fix.

## What to check

Review the dependency graph’s dependents view for the action repository. Check that
the response plan accounts for affected downstream projects when communicating the
fix.
