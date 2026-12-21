---
type: SecurityPractice
title: "Check nested actions inside composite actions"
description: "Verify that every nested action resolves to reviewed code."
tags: [github-actions, dependencies, supply-chain]
sources:
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#avoid-actions-with-mutable-dependencies"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Check nested actions inside composite actions

## When it applies

A fixed outer commit can invoke an inner action by a moving reference.

## What to check

Open the composite action manifest at the selected revision. Follow nested `uses`
entries and check each against the applicable lockfile or full commit pin. Repeat
for nested composites.
