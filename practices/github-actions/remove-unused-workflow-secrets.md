---
type: SecurityPractice
title: "Remove unused workflow secrets"
description: "Periodically reconcile registered secrets with active consumers."
tags: [github-actions, secrets, configuration]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#use-secrets-for-sensitive-information"
    title: "GitHub Docs — Secure use reference"
---

# Remove unused workflow secrets

## When it applies

Retired jobs can leave credentials available to future workflow code.

## What to check

Compare secret names with current workflows and their callers. Confirm whether each
unmatched secret still serves a purpose and remove obsolete entries.
