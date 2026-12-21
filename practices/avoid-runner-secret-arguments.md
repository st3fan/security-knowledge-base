---
type: SecurityPractice
title: "Keep secrets out of process arguments on shared hosts"
description: "Prevent other jobs on the runner from reading command-line credentials."
tags: [github-actions, infrastructure, secrets]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#hardening-for-self-hosted-runners"
    title: "GitHub Docs — Secure use reference"
---

# Keep secrets out of process arguments on shared hosts

## When it applies

Processes running alongside a job may see expanded command arguments even when
workflow logs mask them.

## What to check

Inspect scripts and action wrappers for commands that place a secret in an argument.
Check the tool’s supported credential inputs and choose one that keeps the value out
of the process listing.
