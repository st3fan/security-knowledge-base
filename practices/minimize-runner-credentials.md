---
type: SecurityPractice
title: "Remove unnecessary credentials from runner hosts"
description: "Check which host credentials are available to workflow processes."
tags: [github-actions, infrastructure, secrets]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#hardening-for-self-hosted-runners"
    title: "GitHub Docs — Secure use reference"
---

# Remove unnecessary credentials from runner hosts

## When it applies

A self-hosted job may inherit the runner account’s access even when the workflow
declares no secrets.

## What to check

Review the machine image, provisioning steps and runner account’s accessible files
for SSH keys and service tokens. Require a job-specific reason for each credential
left on the host.
