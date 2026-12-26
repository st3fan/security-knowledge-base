---
type: SecurityPractice
title: "Register runners at the level responsible for managing them"
description: "Match runner administration rights to the team that owns the machines."
tags: [github-actions, infrastructure, authorization, configuration]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#planning-your-management-strategy-for-self-hosted-runners"
    title: "GitHub Docs — Secure use reference"
---

# Register runners at the level responsible for managing them

## When it applies

The registration level determines who can administer a runner. Placing it outside the
owning team’s scope can split oversight.

## What to check

Identify the responsible team. For central management, check the highest shared
enterprise or organization scope. For distributed management, choose the highest
scope owned by each team. Review [job access](restrict-runner-groups.md)
independently.
