---
type: SecurityPractice
title: "Rotate long-lived workflow secrets periodically"
description: "Limit how long an undetected credential leak remains useful."
tags: [github-actions, secrets, authentication]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#use-secrets-for-sensitive-information"
    title: "GitHub Docs — Secure use reference"
  - resource: "https://learn.github.com/well-architected/application-security/recommendations/actions-security/#inventory-and-reduce-remaining-secrets"
    title: "GitHub Learn — Securing GitHub Actions Workflows"
---

# Rotate long-lived workflow secrets periodically

## When it applies

Workflows that reuse static credentials can keep the same compromised value active
across many runs.

## What to check

Review issuance and replacement dates for active credentials. Use the [secret
inventory](inventory-actions-secrets.md) to find stale entries. Confirm the issuer
rotates each credential and the consuming workflows receive the replacement.
