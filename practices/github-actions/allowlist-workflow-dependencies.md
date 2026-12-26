---
type: SecurityPractice
title: "Allow only approved actions and reusable workflows"
description: "Limit external workflow dependencies through the effective Actions policy."
tags: [github-actions, authorization, configuration, supply-chain]
sources:
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#restrict-allowed-actions"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Allow only approved actions and reusable workflows

## When it applies

A policy allowing every Marketplace listing or every verified publisher can admit
code nobody on the team reviewed.

## What to check

Inspect the enterprise and organization allowlists. Limit them to GitHub-authored
components and individually approved actions and reusable workflows. Flag wildcard
entries that extend trust beyond the approved set.
