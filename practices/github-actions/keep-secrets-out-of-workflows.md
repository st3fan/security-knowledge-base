---
type: SecurityPractice
title: "Keep credentials out of workflow files"
description: "Use GitHub secrets for sensitive values referenced in workflow YAML."
tags: [github-actions, secrets, configuration]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#use-secrets-for-sensitive-information"
    title: "GitHub Docs — Secure use reference"
---

# Keep credentials out of workflow files

## When it applies

Anyone who can read the workflow can recover a credential embedded in it.

## What to check

Check `env`, `with` and `run` for literal passwords, keys and tokens. Confirm
sensitive values come from the `secrets` context or another protected source.
