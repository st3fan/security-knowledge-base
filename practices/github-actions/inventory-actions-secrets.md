---
type: SecurityPractice
title: "Inventory Actions secrets and their owners"
description: "Record the purpose, owner and repository access of each stored secret."
tags: [github-actions, secrets, authorization, configuration]
sources:
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#inventory-and-reduce-remaining-secrets"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Inventory Actions secrets and their owners

## When it applies

An organization secret can reach several repositories, and a single workflow shows
only part of that access.

## What to check

Use the Actions secrets API to enumerate organization, repository and environment
entries. Reconcile names and access policies with the recorded owners, purposes and
allowed repositories. Use the enterprise credential inventory for credentials that
grant access to GitHub.
