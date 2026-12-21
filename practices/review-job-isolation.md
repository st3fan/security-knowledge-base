---
type: SecurityPractice
title: "Check what one workflow job can change for another"
description: "Identify shared resources that let a less trusted job influence a privileged job."
tags: [github-actions, infrastructure, supply-chain, authorization]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#using-third-party-actions"
    title: "GitHub Docs — Secure use reference"
---

# Check what one workflow job can change for another

## When it applies

Separate job definitions can still share writable directories or a container runtime
on the same host.

## What to check

Compare each job’s mounts, work directories and Docker socket access. Flag paths
where a third-party step can change files consumed by a trusted job or control its
containers.
