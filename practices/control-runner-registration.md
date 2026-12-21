---
type: SecurityPractice
title: "Limit which repositories can register self-hosted runners"
description: "Use organization policy to control repository-level runner creation."
tags: [github-actions, infrastructure, authorization, configuration]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#hardening-for-self-hosted-runners"
    title: "GitHub Docs — Secure use reference"
---

# Limit which repositories can register self-hosted runners

## When it applies

Repositories can create their own execution environments outside a centrally managed
pool when registration is unrestricted.

## What to check

Inspect the organization’s repository-level runner creation policy. Compare the
permitted repositories with the teams authorized to manage their own machines.
