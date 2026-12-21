---
type: SecurityPractice
title: "Start each just-in-time runner in a clean environment"
description: "Check how reused hardware is prepared for the next job."
tags: [github-actions, infrastructure, secrets]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#hardening-for-self-hosted-runners"
    title: "GitHub Docs — Secure use reference"
---

# Start each just-in-time runner in a clean environment

## When it applies

Removing a runner registration can leave files, credentials or modified tools on the
underlying machine.

## What to check

Inspect the provisioning sequence between jobs. Verify automation restores a clean
environment before the next runner starts. A fresh registration alone gives no
evidence that the workspace was cleared.
