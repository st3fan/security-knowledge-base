---
type: SecurityPractice
title: "Delete workflow logs that expose secrets"
description: "Remove the run logs containing a visible credential."
tags: [github-actions, secrets, logging]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#use-secrets-for-sensitive-information"
    title: "GitHub Docs — Secure use reference"
---

# Delete workflow logs that expose secrets

## When it applies

A stored log keeps disclosing the value to readers even after the workflow is fixed.

## What to check

Identify each affected run and verify that its exposed logs were deleted. Track
[credential rotation](rotate-exposed-workflow-secrets.md) separately.
